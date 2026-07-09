p="""
------STORM GOODS & SERVICES------
Our Products - Price(per product) - P-Code :
 1) Target - 1$ - ss
 2) Bullets - 2$ - dd
 3) Magnum - 10$ - mm
 4) Fake Passport - 50$ - pp
 5) Graveyard - 70$ - gg
 6) Rum - 20$ - rr
 7) Brain - 1$ - bb
--------------------
 Note: 
--------------------
 [I] To buy products - type the code
 [II] This is the most basic code, thats why the steps are long.
 [III] press enter to leave the option blank
 [IV] Without address your product will not be delivered
 [V] Only fill integer values in quantity
 ----------------------------------
 ------STORM GOODS & SERVICES------
 ----------------------------------
"""
brand="""
 ----------------------------------
 ------STORM GOODS & SERVICES------
 ----------------------------------
"""
print(p)

ss="target"
ps=1
dd="Bullets"
pd=2
mm="Magnum"
pm=10
pp="Fake Passport"
ppm=50
gg=" Graveyard "
pg=70
rr="Rum"
pr=20
bb="Brain"
pb=1
a=str(input("Product-1(Type code) :  "))
if (a=="ss") :
    a2=int(input("Quantity of : "+ss +" : "))
    ap=ps
elif (a=="dd") :
    a2=int(input("Quantity of : "+dd +" : "))
    ap=pd
elif (a=="mm") :
    a2=int(input("Quantity of : "+mm +" : "))
    ap=pm
elif (a=="pp") :
    a2=int(input("Quantity of : "+pp +" : "))
    ap=ppm
elif (a=="gg") :
    a2=int(input("Quantity of : "+gg +" : "))
    ap=pg
elif (a=="bb") :
    a2=int(input("Quantity of : "+bb +" : "))
    ap=pb
elif (a=="rr") :
    a2=int(input("Quantity of : "+rr +" : "))
    ap=pr
else:
    print("item not available")
    a2=0
    ap=0
# --------------------------- 
if(a!=None ):
    b=str(input("Product-2(Type code) :  "))
    if (b=="ss") :
        b2=int(input("Quantity of : "+ss +" : "))
        bp=ps
    elif (b=="dd") :
        b2=int(input("Quantity of : "+dd +" : "))
        bp=pd
    elif (b=="mm") :
        b2=int(input("Quantity of : "+mm +" : "))
        bp=pm
    elif (b=="pp") :
        b2=int(input("Quantity of : "+pp +" : "))
        bp=ppm
    elif (b=="gg") :
        b2=int(input("Quantity of : "+gg +" : "))
        bp=pg
    elif (b=="bb") :
        b2=int(input("Quantity of : "+bb +" : "))
        bp=pb
    elif (b=="rr") :
        b2=int(input("Quantity of : "+rr +" : "))
        bp=pr
    else:
        print("item not available")
        b2=0
        bp=0
    
    # --------------------------- 
if(b!=None ):
    c=str(input("Product-3(Type code) :  "))
    if (c=="ss") :
        c2=int(input("Quantity of : "+ss +" : "))
        cp=ps
    elif (c=="dd") :
        c2=int(input("Quantity of : "+dd +" : "))
        cp=pd
    elif (c=="mm") :
        c2=int(input("Quantity of : "+mm +" : "))
        cp=pm
    elif (c=="pp") :
        c2=int(input("Quantity of : "+pp +" : "))
        cp=ppm
    elif (c=="gg") :
        c2=int(input("Quantity of : "+gg +" : "))
        cp=pg
    elif (c=="bb") :
        c2=int(input("Quantity of : "+bb +" : "))
        cp=pb
    elif (c=="rr") :
        c2=int(input("Quantity of : "+rr +" : "))
        cp=pr
    else:
        print("item not available")
        c2=0
        cp=0
    # --------------------------- 
if( c!=None ):
    d=str(input("Product-4(Type code) :  "))
    if (d=="ss") :
        d2=int(input("Quantity of : "+ss +" : "))
        dp=ps
    elif (d=="dd") :
        d2=int(input("Quantity of : "+dd +" : "))
        dp=pd
    elif (d=="mm") :
        d2=int(input("Quantity of : "+mm +" : "))
        dp=pm
    elif (d=="pp") :
        d2=int(input("Quantity of : "+pp +" : "))
        dp=ppm
    elif (d=="gg") :
        d2=int(input("Quantity of : "+gg +" : "))
        dp=pg
    elif (d=="bb") :
        d2=int(input("Quantity of : "+bb +" : "))
        dp=pb
    elif (d=="rr") :
        d2=int(input("Quantity of : "+rr +" : "))
        dp=pr
    else:
        print("item not available")
        d2=0
        dp=0
    # --------------------------- 
if(d!=None ):
    e=str(input("Product-5(Type code) :  "))
    if (e=="ss") :
        e2=int(input("Quantity of : "+ss +" : "))
        ep=ps
    elif (e=="dd") :
        e2=int(input("Quantity of : "+dd +" : "))
        ep=pd
    elif (e=="mm") :
        e2=int(input("Quantity of : "+mm +" : "))
        ep=pm
    elif (e=="pp") :
        e2=int(input("Quantity of : "+pp +" : "))
        ep=ppm
    elif (e=="gg") :
        e2=int(input("Quantity of : "+gg +" : "))
        ep=pg
    elif (e=="bb") :
        e2=int(input("Quantity of : "+bb +" : "))
        ep=pb
    elif (e=="rr") :
        e2=int(input("Quantity of : "+rr +" : "))
        ep=pr
    else:
        print("item not available")
        e2=0
        ep=0
    # ---------------------------
if(e!=None ): 
    f=str(input("Product-6(Type code) :  "))
    if (f=="ss") :
        f2=int(input("Quantity of : "+ss +" : "))
        fp=ps
    elif (f=="dd") :
        f2=int(input("Quantity of : "+dd +" : "))
        fp=pd
    elif (f=="mm") :
        f2=int(input("Quantity of : "+mm +" : "))
        fp=pm
    elif (f=="pp") :
        f2=int(input("Quantity of : "+pp +" : "))
        fp=ppm
    elif (f=="gg") :
        f2=int(input("Quantity of : "+gg +" : "))
        fp=pg
    elif (f=="bb") :
        f2=int(input("Quantity of : "+bb +" : "))
        fp=pb
    elif (f=="rr") :
        f2=int(input("Quantity of : "+rr +" : "))
        fp=pr
    else:
        print("item not available")
        f2=0
        fp=0
    # --------------------------- 
if(f!=None ):
    g=str(input("Product-7(Type code) :  "))
    if (g=="ss") :
        g2=int(input("Quantity of : "+ss +" : "))
        gp=ps
    elif (g=="dd") :
        g2=int(input("Quantity of : "+dd +" : "))
        gp=pd
    elif (g=="mm") :
        g2=int(input("Quantity of : "+mm +" : "))
        gp=pm
    elif (g=="pp") :
        g2=int(input("Quantity of : "+pp +" : "))
        gp=ppm
    elif (g=="gg") :
        g2=int(input("Quantity of : "+gg +" : "))
        gp=pg
    elif (g=="bb") :
        g2=int(input("Quantity of : "+bb +" : "))
        gp=pb
    elif (g=="rr") :
        g2=int(input("Quantity of : "+rr +" : "))
        gp=pr
    else:
        print("item not available")
        g2=0
        gp=0
    # --------------------------- 
if(g!=None  ):
    h=str(input("add-Product(Type code) :  "))
    if (h=="ss") :
        h2=int(input("Quantity of : "+ss +" : "))
        hp=ps
    elif (h=="dd") :
        h2=int(input("Quantity of : "+dd +" : "))
        hp=pd
    elif (h=="mm") :
        h2=int(input("Quantity of : "+mm +" : "))
        hp=pm
    elif (h=="pp") :
        h2=int(input("Quantity of : "+pp +" : "))
        hp=ppm
    elif (h=="gg") :
        h2=int(input("Quantity of : "+gg +" : "))
        hp=pg
    elif (h=="bb") :
        h2=int(input("Quantity of : "+bb +" : "))
        hp=pb
    elif (h=="rr") :
        h2=int(input("Quantity of : "+rr +" : "))
        hp=pr
    else:
        print("item not available")
        h2=0
        hp=0
    # --------------------------- 
    
amount=(a2*ap)+(b2*bp)+(c2*cp)+(d2*dp)+(e2*ep)+(f2*fp)+(g2*gp)+(h2*hp)

confirm=str(input("confirm above order? [yes/no] : "))
if(confirm=="yes"):

    print("""
---------------------------------------------
-----------Thanks for Purchasing-------------
---------------------------------------------
""", )
    ad=input("Whats your delivery address : ")
    print("Total Bill : $ ",amount)
print("Your order will be delivered at ", ad , " within 3 days of billing" )
print(brand)
if(confirm=="no"):
    print("order cancelled")
    print(brand)