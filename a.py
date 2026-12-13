class person():
    def__init__(self,n,a):
        self.name=n
        self.age=a
    def disp(self):
        print('My name is',self.name,'i am',self.age,'yrs old')

class emp(person):
    def__init__(self,n,a,s,d):
        self.salary=s
        self.desig=d
        person.__init__(self,n,a)
    def show(self)
        self.disp()
        print('i am working as a', self.desig,'an geting', self.salary)
o1=emp('frozy',37,4800,'clerk')
o1.show()