name = " aNnA KaRlSsOn "
name = name.strip()
name = name.title()
name = name.replace(" ", "-")
print(name)
#task02
attacks = ("SSH Login", "Port Scan", "File Upload",
           "SQL Injection", "Privilege Escalation",
           "Data Exfiltration")
print(attacks[:3])
print(attacks[-2:])
print(attacks[::2])