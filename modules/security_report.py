import json
import os
from datetime import datetime

from modules.router_audit import router_audit


def generate_report():
    print("\n--- X7SHAFIN SECURITY REPORT ---")

    results = router_audit()

    report = {
        "toolkit": "X7SHAFIN WIFI SECURITY TOOLKIT",
        "version": "2.0",
        "developer": "X7SHAFIN",
        "generated_at": datetime.now().isoformat(
            timespec="seconds"
        ),
        "audit_results": results
    }

    os.makedirs("reports", exist_ok=True)

    filename = (
        "reports/security_report_"
        + datetime.now().strftime("%Y%m%d_%H%M%S")
        + ".json"
    )

    try:
        with open(
            filename,
            "w",
            encoding="utf-8"
        ) as file:
            json.dump(
                report,
                file,
                indent=4,
                ensure_ascii=False
            )

        print("\nReport successfully generated!")
        print(f"Saved at: {filename}")

    except OSError as error:
        print(f"Could not save report: {error}")
