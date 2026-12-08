const deadline = Date.now() + 8;
while (Date.now() < deadline) {
    // Fixed, deterministic CPU delay used only by the manual seeded-regression gate.
}
process.stdout.write('GROUND_SANDBOX_OK\n');
