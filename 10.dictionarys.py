My_dict = {
    "Key1":"Value1",
    "Key2":"Value2",
    "Key3":"Value3",
    "Key4":"Value4",
}
print(My_dict)
A ={"n":"sarayu","n1":"charani"}
print(A)
BioData = {
    "Name":"Sarayu",
    "Roll.No":"j7",
    "Branch":"CSE AI&ML",
    "Place":"Jayashankar Bhupalpally"
}
print(BioData)
BioData1 = dict(Name="sarayu",Roll_No ="j7",Branch = "CSE AI&ML",Place = "Jayashankar Bhupalpally")
print(BioData)
print(BioData["Name"])
print(BioData["Roll.No"])
print(BioData["Branch"])
print(BioData["Place"])
#using get():
print(BioData.get("Name"))
print(BioData.get("Roll.No"))
print(BioData.get("Branch"))
print(BioData.get("Place"))
BioData["age"]= 17
print(BioData)
BioData.pop("Roll.No")
print(BioData)
BioData.popitem()
print(BioData)
print(BioData.keys())
print(BioData.values())
print(BioData.items())
BioData.update({"Role":"Web Developer","Place":"Hyderabad"})
print(BioData)
for i in BioData.values():
    print(i)
#loop for dictionary:
L=[10,20,30,40,50]
for i in L:
    print(L)
BioData = {
    "Name":"sarayu",
    "Roll.No":"J7",
    "Branch":"CSM",
    "Place":"Bhupalpally"
}
for i in BioData:
    print(i)
for i in BioData.keys():
    print(i)
for i in BioData.values():
    print(i)
for i in BioData.items():
    print(i)
T = (10,(20,30),(40,50))
print(T[2][1])
Students={
    "S1":{"Name":"sarayu","Roll.No":"J7"},
    "S2":{"Name":"charani","Roll.No":"F7"},
    "S3":{"Name":"madhu","Roll.No":"D7"}
}
print(Students["S1"]["Name"])
print(Students["S2"]["Name"])
print(Students["S3"]["Name"])