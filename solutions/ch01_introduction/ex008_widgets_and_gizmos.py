"""

Exercise 8: Widgets and Gizmos

An online shop sells two items: widgets, which weigh 75 grams each, and gizmos, which weigh 112 grams each. 
Read how many of each are in an order, and print the total weight of the order.

"""

weight_widget = 75
weight_gizmo = 112

num_widget = int(input("Enter the number of widgets in your order: "))
num_gizmo = int(input("Enter the number of gizmos in your order: "))

total_widget = weight_widget * num_widget
total_gizmo = weight_gizmo * num_gizmo
total = total_widget + total_gizmo
total_kg = total / 1000

print("The total weight of your order is {} grams ({} kgs)".format(total,total_kg))
