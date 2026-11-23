import csv

def read_csv(filename):
    with open(filename, "r") as file:
        data = csv.DictReader(file)
        return list(data)

Actual = read_csv(r"D:\Dwij_Automation_Assignment\PartB\actual.csv")
Expected = read_csv(r"D:\Dwij_Automation_Assignment\PartB\expected.csv")

Mismatch = []
Unexpected = []
Missing = []

for a in Actual:
    count = 0
    print("a", a["policy_id"])

    for e in Expected:
        print("e", e["policy_id"])

        if a["policy_id"] == e["policy_id"]:
            count = count + 1

            for key in a:

                if key == "premium":
                    if round(float(a[key]), 2) != round(float(e[key]), 2):

                        Mismatch.append({
                            key: {
                                "Actual": a[key],
                                "Expected": e[key]
                            }
                        })

                else:
                    if a[key].lower() != e[key].lower():

                        Mismatch.append({
                            key: {
                                "Actual": a[key],
                                "Expected": e[key]
                            }
                        })

    if count == 0:
        Unexpected.append(a)
for e in Expected:
    count = 0
    for a in Actual:
        if e["policy_id"] == a["policy_id"]:
            count = count + 1
    if count == 0:
        Missing.append(e)

print("Mismatch:", Mismatch)
print("Unexpected:", Unexpected)
print("Missing:", Missing)
