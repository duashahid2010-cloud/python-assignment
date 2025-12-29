import matplotlib.pyplot as plt  
plt.switch_backend('TkAgg')
apps=["tiktok","insta","youtube"]
#screentime in minutes
screentime=[56, 35, 45]
plt.pie(screentime, labels = apps,
        autopct = '%1.1f%%')  
plt.title("show the usage of app")  
plt.show()