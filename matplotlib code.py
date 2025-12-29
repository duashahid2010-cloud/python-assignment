import matplotlib.pyplot as plt  
plt.switch_backend('TkAgg')  
data = [10, 20, 20, 30, 40, 40, 40, 50]  
plt.hist(data)  # Histogram plot
plt.xlabel("Values")  
plt.ylabel("Frequency")  
plt.title("Simple Histogram")  
plt.show()