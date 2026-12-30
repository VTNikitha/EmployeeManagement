class person:
  def __init__(self,name,age):
    self.name=name
    self.age=age
  def display(self):
    print(f'name : {self.name}')
    print(f'age : {self.age}')

class employee(person):
  def __init__(self,name,age,job_role):
    self.name=name
    self.age=age
    self.job_role=job_role

  def job_details(self):
    print(f'name : {self.name}')
    print(f'job_role : {self.job_role}')
emp1=employee('johns',24,'developer')
emp1.job_details()
print('--------------------------')
print(emp1.name)
print('----------------------------')
print(emp1.age)
print('----------------------------')
emp1.display()