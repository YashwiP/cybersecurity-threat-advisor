import pickle
import pandas as pd

model = pickle.load(open("model.pkl","rb"))

failed_logins = int(input("Enter number of failed logins: "))
unusual_ip = int(input("Unusual IP detected? (1=yes,0=no): "))
malware = int(input("Malware detected? (1=yes,0=no): "))
traffic = int(input("Traffic spike? (1=yes,0=no): "))


input_data = pd.DataFrame([[failed_logins, unusual_ip, malware, traffic]],
columns=['failed_logins','unusual_ip','malware_detected','traffic_spike'])

prediction = model.predict(input_data)

print("\nThreat Detected:", prediction[0])

if prediction[0] == "Brute Force":
    print("Recommendation: Enable account lockout and MFA")

elif prediction[0] == "Malware":
    print("Recommendation: Run antivirus scan and isolate device")

elif prediction[0] == "DDoS":
    print("Recommendation: Enable firewall and rate limiting")

else:
    print("Recommendation: Monitor system activity")