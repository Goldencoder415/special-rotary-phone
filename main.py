class rectangle():                                   #this is a class
    def __init__ ( self, l ,w ):
          self.length = l
          self.width = w
                                                     #this is a function
    def rectangle_area(self):
        return self.length * self.width
newrectangle = rectangle(5, 10)
                                                    #this is print statement
print("dimensions of rectangle - lenght : %d width : %d",)
print("dimensions of rectangle - lenght : %d width : %d" % (newrectangle.length, newrectangle.width))
print("area of rectangle : %d" % newrectangle.rectangle_area())