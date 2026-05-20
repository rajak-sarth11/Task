# from abc import ABC, abstractmethod
#
# class Remote(ABC):
#     @abstractmethod
#     def power(self):
#         pass
#
# class SonyTV(Remote):
#     def power(self):
#         print("Sony TV ON")
#
#++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++==

from abc import ABC, abstractmethod

class Notification(ABC):
    @abstractmethod
    def send(self):
        pass


class Email(Notification):
      def send(self):
          print("Email is send")

class SMS(Notification):
      def send(self):
          print("SMS is send")



ob1 = Email()
ob2 = SMS()
ob1.send()
ob2.send()

#-----------------------------------------------------------------------------------------------------------------------

from abc import ABC, abstractmethod

class Shape(ABC):

    @abstractmethod
    def Area(self):
        pass
    @abstractmethod
    def Describe(self):
        pass


class Rectangle(Shape):
    def Area(self, length, breath):
        self.Area = length * breath

    def Describe(self):
         print(f"Area of this shape is ", self.Area)

class circle(Shape):
    def Area(self, r):
        self.Area = int(3.1 * r * r)
        print(self.Area)
    def Describe(self):
          print(f"Area of this shape is ", self.Area)
          pass



obj1 = Rectangle()
obj1.Area(1200, 300)
obj1.Describe()

obj2 = circle()
obj2.Area(10)
obj2.Describe()

