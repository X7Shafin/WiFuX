def ask_question(question):
    while True:
        answer = input(
            f"{question} (y/n): "
        ).strip().lower()

        if answer in ("y", "n"):
            return answer == "y"

        print("Please enter y or n.")


def router_audit():
    print("\n--- ROUTER SECURITY CHECKLIST ---")

    print(
        "\nAnswer the following questions "
        "based on your router settings.\n"
    )

    checks = [
        (
            "Is WPA2-AES or WPA3 security enabled?",
            "Wi-Fi encryption"
        ),
        (
            "Is WPS disabled?",
            "WPS configuration"
        ),
        (
            "Is router firmware up to date?",
            "Firmware update"
        ),
        (
            "Has the default router admin password been changed?",
            "Admin password"
        ),
        (
            "Are you using a unique Wi-Fi password?",
            "Wi-Fi password"
        ),
    ]

    results = []

    for question, label in checks:
        answer = ask_question(question)

        results.append({
            "item": label,
            "secure": answer
        })

    print("\n--- AUDIT RESULT ---")

    secure_count = 0

    for item in results:
        status = "PASS" if item["secure"] else "CHECK"

        if item["secure"]:
            secure_count += 1

        print(f"{item['item']}: {status}")

    print(
        f"\nChecklist score: "
        f"{secure_count}/{len(results)}"
    )

    return resultsa
