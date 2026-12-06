 # File 2: main.py
import instarea
 
plot_area = instarea.acres_to_sq_m(0.5)
 
# One classroom: trapezium with parallel sides 10 m and 12 m,
# and height 6 m. Area = 1/2 * (10 + 12) * 6 = 66 sq. m.
classroom = (10 + 12) * 6 / 2
computer_lab = 75
seminar_hall = 132
tutorial_rooms = 33
library = 150
faculty_room = 10 * 12
 
total_required = (classroom + computer_lab + seminar_hall +
                  tutorial_rooms + library + faculty_room)
free_space = plot_area - total_required
 
print("Plot area:", round(plot_area, 2), "sq. m")
print("Total infrastructure area:", total_required, "sq. m")
print("Remaining free space:", round(free_space, 2), "sq. m")
print("Remaining area:", round(instarea.sq_m_to_acres(free_space), 3), "acres")
print("Remaining area:", round(instarea.sq_m_to_acres(free_space) * 40, 2), "gunthas")
