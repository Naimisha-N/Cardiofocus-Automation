from datetime import datetime

def report(message,status="INFO"):
    timestamp=datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    output=f"[{timestamp}] [{status}] {message}"
    print(output)
    with open ("test_report.txt","a") as f:
        f.write(output+"\n")

