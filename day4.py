python = {"momoo","suttu","kunj"}
Datascience = {"yahoo","manu","shibu"}
python.add("kunju")
Datascience.remove("yahoo")
print("python"and "Datascience" )
print(python-Datascience)
print(python ^ Datascience)
course = {
    "python" : len(python),
    "Datascience" : len(Datascience)

}
for x,y in course.items():
    print(f"Course: {x}, students: {y}")

new_dir = {
    "python" : len(python) * 2,
    "dataScience" : len(Datascience) * 2
}
print("\nExpected growth")
print("----------------")
for x,y in new_dir.items():
    print(f"{x} : {y}")
