import flet as ft

def main(page: ft.Page):
    page.title = "Возраст и имя"
    
    age_name = ft.Text("Напишите имя и возраст")
    
    history = []
    
    def click_button(_):
        parts = name_age_input.value.strip().split()
        
        if len(parts) == 2: 
            name, age = parts[0], parts[1]
            
            if not name.isdigit() and age.isdigit():
                age_name.value = f"Привет, {name}! Тебе {age} лет."
            else:
                age_name.value = "Пожалуйста, введите сначала имя, потом возраст"
        else:
            age_name.value = "Введите имя и возраст через пробел"
        
        name_age_input.value = ""
        page.update()
            
    
    name_age_input = ft.TextField(label="Введите имя и возраст:", on_submit=click_button)
    page.add(age_name, name_age_input)
    
ft.app(target=main)