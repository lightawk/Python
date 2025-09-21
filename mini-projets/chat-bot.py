import customtkinter as ctk

# Fonction de reponse du ChatBot
def chatbot_response(user_input):
    responses = {
        "bonjour": "Bonjour ! Comment puis-je vous aider ?",
        "comment ça va ?": "Je suis un programme, donc je vais toujours bien !",
        "quelle heure est-il ?": "Je ne peux pas dire l'heure exacte, mais il est temps de coder !",
        "au revoir": "Au revoir ! Passez une excellente journée !"
    }
    return responses.get(user_input.lower(), "Désolé, je ne comprends pas votre question...")

def send_message(event=None):
    user_message = user_input.get()
    # Si le message n'est pas vide
    if user_message.strip() != "":
        chat_history.configure(state="normal")
        chat_history.insert("end", f"Vous: {user_message}\n", "user")
        bot_response = chatbot_response(user_message)
        chat_history.insert("end", f"ChatBot: {bot_response}\n", "bot")
        chat_history.configure(state="disabled")
        chat_history.see("end")
        user_input.delete(0, "end")

app = ctk.CTk()
app.geometry("500*600")
app.title("ChatBot")

# En-tete
header = ctk.CTkLabel(app, text="Bienvenue sur le ChatBot", font=("Arial", 18, "bold"))
header.pack(pady=10)

# Zone d'affichage des messages
chat_history = ctk.CTkTextbox(app, height=400, state="disabled")
chat_history.tag_config("user", foreground="white")
chat_history.tag_config("bot", foreground="green")
chat_history.pack(pady=10, padx=10, fill="both", expand=True)
chat_history.configure(font=("Arial", 16))

# Champ de saisie de l'utilisateur
user_input_frame = ctk.CTkFrame(app)
user_input_frame.pack(pady=10, padx=10, fill="x")

# Champ de saisie pour le texte
user_input = ctk.CTkEntry(user_input_frame, placeholder_text="Entrez votre message ici...", width=350)
user_input.pack(side="left", padx=5)

# Bouton
send_button = ctk.CTkButton(user_input_frame, text="Envoyer")
send_button.pack(side="left")

# Associer la touche "Entree" du clavier au champ de saisie pour envoyer le message
app.bind("<Return>", send_message)

app.mainloop()