import csv,os
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def filereader(fileNmae):
    with open(os.path.join(BASE_DIR, fileNmae)) as file:
        return list(csv.DictReader(file))
    
def clean(value):
    value = value.strip()
    try:
        return float(value)
    except ValueError:
        return value.lower()

def dictdata(rows,key):
    data={}
    for row in rows:
        k=row[key].strip()
        if k in data:
            raise ValueError("duplicate key",k)
        data[k]=row
    # print(data)    
    return data


def compare(expected,actual,key):
    exp=dictdata(expected,key)
    act=dictdata(actual,key)
    missing=[]
    for k in exp:
        if k not in act:
            missing.append(k)

    unexpected=[]
    for k in act:
        if k not in exp:
          unexpected.append(k)  

    mismatch=[]
    for k in exp:
        if k in act:
            for field in exp[k]:
                print(k)
                print("k:",exp[k][field])
                if clean(exp[k][field]) != clean(act[k][field]):
                    mismatch.append([k,field,exp[k][field],act[k][field]])
                    
    return missing,unexpected,mismatch

expected=filereader("expected.csv")
actual=filereader("actual.csv")
missing,unexpected,mismatch=compare(expected,actual,"policy_id") 
print("missing_value:",missing) 
print("unexpected:",unexpected)
print("mismatch:",mismatch)           
            

    

        
        


