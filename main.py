import tkinter as tk

window = tk.Tk()
window.geometry("1024x1080")
window.title("App heading")

products = ["Apple", "Bananna", "Date", "Elderberry", "Cherry"]
fruit_info = {
    "Apple": "Apple description",
    "Bananna": "Bananna description",
    "Date": "Date description",
    "Elderberry": "Elderberry description",
    "Cherry": "Cherry description"
}

def show_item_info(event):
    selection = listbox.curselection()
    name = listbox.get(selection)

    product_info.configure(state="normal")
    product_info.delete("1.0", tk.END)
    product_info.insert(tk.END, fruit_info[name])
    product_info.configure(state="disabled")

listbox = tk.Listbox(window, height=70)
listbox.pack(side="left", padx=0)


for product in products:
    listbox.insert(tk.END, product)

listbox.bind("<<ListboxSelect>>", show_item_info)

product_info = tk.Text(window, width=300, font=("Arial", 14))
product_info.pack(side="left")

window.mainloop()