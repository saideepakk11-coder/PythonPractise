class employee:
    def work(self):
        print("Employee working")
    
class Developer(employee):
    def work(self):
        print("Developer is coding !")
        super().work()

class Testing(Developer):
    def work(self):
        print("Tester is testing the app !")
        super().work()
        
t = Testing()
t.work()