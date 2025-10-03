# explaining order system
from pyscript import display, document

def ordering_system(e):
    item1 = document.getElementById("food1")
    item2 = document.getElementById("food2")
    item3 = document.getElementById("food3")
    item4 = document.getElementById("food4")
    item5 = document.getElementById("food5")
    name = document.getElementById("User").value
    address = document.getElementById("Address").value
    number = document.getElementById("Number").value
    total = (float(item1.value) * item1.checked +
            float(item2.value) * item2.checked +
            float(item3.value) * item3.checked +
            float(item4.value) * item4.checked +
            float(item5.value) * item5.checked)
    
    display(f'Order for: {name}')
    display(f'Address: {address}')
    display(f'Number: {number}')
    display(f'Total: {total}')