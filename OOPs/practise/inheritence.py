class Employee():
    def work(self):
        print("Employee is working !")
        
class Developer(Employee):
    def code(self):
        print("Developer is coding !")

class Tester(Developer):
    def test(self):
        print("Tester is testing the app !")

d = Developer()
t = Tester()
d.work()
d.code()

t.work()
t.test()
