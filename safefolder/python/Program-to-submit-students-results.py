print("""
Hello users! Welcome...

This programe will help you to record the grades of your students
      
****note : all marks are out of 100 of only 3 main subjects maths, science and sst

""")

cl="""
-------------Input Code-----------
      
1) To exit program : esc
2) to trigger interest code : ic
3) to trigger order code : orc

---------Interest Codes-----------

1) To exit interest code : esc
2) to add student info. : si
3) to delete any student info. : desi
4) to activate order code : orc
5) to activate input code : ipc    
      
---------Order Code----------------

1) To print full students list : fsl
2) to get particular students marks list : psl
3) to activate interest code : ic   
4) to exit order code : esc
5) to activate input code : ipc   
6) to print code list : cl


"""
print(cl)
# -------------------------------------------------------

a=True
d={}
ipc="esc"
ic="esc"
orc="esc"
z="""
-------------------------------------------------------
-------------------------------------------------------
"""
while a:
    
    

    # --------------------------------
    

# 1) To exit program : esc
# 2) to trigger interest code : ic---------------
# 3) to trigger order code : orc
    ipc=input("Input code: ")
    if (ipc=="esc"):
        a=False
    elif(ipc=="ic"):
        ic=input("[From ipc]interest code: ")
    elif(ipc=="orc"):
        orc=input("Order code: ")
# ---------------------------------------
    if(ic=="orc"):
        orc=input("Order code: ")
    elif(ic=="esc"):
        ipc="esc"

    if(orc=="cl"):
        print(cl)
    elif (orc=="fsl"):
        print(z)
        print(d.items())
        print(z)
        orc="esc"

    elif(orc=="psl"):

        while(orc=="psl"):
            print(z)
            r=str(input("enter student rollno. : "))
            n=str(input("enter students name: "))
            rn=n+r
            nc=n+r+" class"
            
            
            # ----------------------------
            nm=n+r+" maths marks"
            nsc=n+r+" science marks"
            nss=n+r+" sst marks"
    
            print(nc,"=",d.get(nc,"null"))
            print(nm,"=",d.get(nm,"null"))
            print(nsc,"=",d.get(nsc,"null"))
            print(nss,"=",d.get(nss,"null"))
            orc=input("Order code: ")
# ---------------------------------

    elif(orc=="ic"):
        ic=input("[from orc]interest code: ")



        # ---------------------------------
    while(ic=="si"):
        # -----------------------------
        print(z)
        print(d.items())
        print(z)
        r=str(input("Enter student Rollno. : "))
        n=str(input("Enter student name: "))
        rn=n+r
        nc=n+r+" class"
        c=str(input("enter student class: "))
        nr=n+r+ " roll no."
        print(z)
        sq=input("Type (s) to update single --marks-- __OR__ Type (m) to add whole --info./marks.--: ")
        if(sq=="m"):
# ---------------------------------
            print(z)
            m=input("enter maths marks: ")
            nm=n+r+" maths marks"
            sc=input("enter science marks: ")
            nsc=n+r+" science marks"
            ss=input("enter sst marks: ")
            nss=n+r+" sst marks"
            d.update({rn: "<--Name" , nc:c , nr:r, nm:m , nsc:sc, nss:ss})
        
        elif(sq=="s"):
            print(z)
            print("Note : To update any marks remember to create a database by typing 'm' before you update!!")
            print(z)
            q=input("want to start? [yes/no]: ")
            while(q=="yes"):
                print(z)
                print(nm," -- ",nsc," -- ",nss)
                dil=input("Type the key precisely from above in which you want to add new value : ")
                nv=input("Enter the new value : ")
                d[dil]=nv
                q="no"
            
# -------------------------
        
        
        print(z)
        print(d.items())
        print(z)
        ic=input("Want to update more? [yes / no] : ")
        if (ic=="yes"):
            ic="si"
        print(z)


# -------------------------------------------
    
    while(ic=="desi"):
        print(z)
        r=str(input("enter student rollno. : "))
        n=str(input("enter students name: "))
        rn=n+r
        nc=n+r+" class"
        c=str(input("enter student class: "))
        nr=n+r+ " roll no."
        
        # ----------------------------
        nm=n+r+" maths marks"
        nsc=n+r+" science marks"
        nss=n+r+" sst marks"
        print(z)

        q=input("want to start? [yes/no]: ")
        while(q=="yes"):
            print(z)
            sq=input("Type (s) to delete single info./marks OR Type (m) to delete whole info./marks.: ")
            print(z)
            if (sq=="s"):
                print(rn,"**<--Name"," -- ",nc," -- ",nr," -- ",nm," -- ",nsc," -- ",nss)
                dil=input("Type the key precisely from above that you want to delete: ")
                d.pop(dil,"key doesn't matched")

            elif(sq=="m"):
                d.pop(nr,"key doesn't matched")
                d.pop(rn,"key doesn't matched")
                d.pop(nc,"key doesn't matched")
                d.pop(nm,"key doesn't matched")
                d.pop(nsc,"key doesn't matched")
                d.pop(nss,"key doesn't matched")
            print("updated-->",d.items())
            q=input("want to delete more? [yes/no] : ")
            print(z)
        ic=input("[From desi]interest code: ")




    
    