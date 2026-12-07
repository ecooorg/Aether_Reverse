import os
from aether.config_loader import load_settings
from aether.storage.db import record_api_call,record_tokens

_CALLS_THIS_PULSE=0
_TOKENS_THIS_PULSE=0


def reset_pulse_budget():
    global _CALLS_THIS_PULSE,_TOKENS_THIS_PULSE
    _CALLS_THIS_PULSE=0
    _TOKENS_THIS_PULSE=0


def has_api_key():
    """Return whether any supported Gemini API key is configured."""
    return bool(_configured_api_keys())


def _configured_api_keys():
    """Return configured Gemini keys in deterministic priority order."""
    keys=[]
    for name in ("GEMINI_API_KEY_8","GEMINI_API_KEY_9","GEMINI_API_KEY"):
        value=os.getenv(name,"").strip()
        if value and value not in keys:
            keys.append(value)
    return keys


def generate(prompt,deep=False,response_schema=None):
    global _CALLS_THIS_PULSE,_TOKENS_THIS_PULSE
    settings=load_settings()
    runtime=settings["runtime"]
    keys=_configured_api_keys()
    if not keys:
        raise RuntimeError("Configure GEMINI_API_KEY_8 and/or GEMINI_API_KEY_9 in GitHub Actions secrets")
    if _CALLS_THIS_PULSE>=runtime["max_api_calls_per_pulse"]:
        raise RuntimeError("Aether per-pulse API call budget exhausted")
    if _TOKENS_THIS_PULSE>=runtime["max_tokens_per_pulse"]:
        raise RuntimeError("Aether per-pulse token budget exhausted")
    from google import genai
    model=os.getenv("AETHER_DEEP_MODEL" if deep else "AETHER_FAST_MODEL",
                    runtime["deep_model"] if deep else runtime["fast_model"])
    config={"response_mime_type":"application/json","response_schema":response_schema} if response_schema else None
    _CALLS_THIS_PULSE+=1
    failures=[]
    response=None
    for index,key in enumerate(keys):
        try:
            client=genai.Client(api_key=key)
            response=client.models.generate_content(model=model,contents=prompt,config=config)
            break
        except Exception as exc:
            # Do not log exception text: SDK errors may contain request metadata.
            failures.append(type(exc).__name__)
            if index==len(keys)-1:
                _CALLS_THIS_PULSE-=1
                raise RuntimeError(
                    "All configured Gemini API keys failed ("+", ".join(failures)+")"
                ) from exc
    usage=getattr(response,"usage_metadata",None)
    tokens=max(0,int(getattr(usage,"total_token_count",0) or 0)) if usage else 0
    _TOKENS_THIS_PULSE+=tokens
    record_api_call()
    record_tokens(tokens)
    return response.text or ""
