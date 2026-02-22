import matplotlib.pyplot as plt

left = [1,2,3,4,5]
height = [10,11,23,36,4]

tick_label= ['one','two','three','fore','five']
plt.bar(left,height, tick_label = tick_label, width= 0.8, color =['blue','orange'] )



plt.xlabel('X axsi')

plt.ylabel('Y axsi')

plt.title('Demo Graph - Customization')

plt.show()