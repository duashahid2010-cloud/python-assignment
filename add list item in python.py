#add list items
#append()
subjectlist=["ai","cn","ds"]
subjectlist.append ("software engineering")
print (subjectlist)

#insert()
subjectlist=["ai","cn","ds"]
subjectlist.insert (2,"software engineering")
print (subjectlist)

#extend()
subjectlist=["ai","cn","ds"]
subjectmarks=[35,38,40]
subjectlist.extend (subjectmarks)
print(subjectlist)



#remove list items
#remove
subjectlist=["ai","cn","ds"]
subjectlist.remove ("ai")
print (subjectlist)

#pop
subjectlist=["ai","cn","ds"]
subjectlist.pop (2)
print (subjectlist)

#delete
subjectlist=["ai","cn","ds"]
del subjectlist [1]
print (subjectlist)

#remove
subjectlist=["ai","cn","ds"]
subjectlist.clear ()
print (subjectlist)
