from stats import get_stats
from datetime import datetime

def generate_report():

    stats = get_stats()

    report = f"""
====================================
CYBERCRYPT SECURITY REPORT
====================================

Generated:
{datetime.now()}

Files Encrypted:
{stats['encrypted']}

Files Decrypted:
{stats['decrypted']}

Last Activity:
{stats['last_activity']}

====================================
END OF REPORT
====================================
"""

    with open(
        "Security_Report.txt",
        "w"
    ) as file:

        file.write(report)

    return "Security_Report.txt"