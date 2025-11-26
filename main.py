import customtkinter as ctk
import random
    
window = ctk.CTk(fg_color="#292929")
window.title("TicTacToe")
ctk.set_default_color_theme("green")

window.iconbitmap("assets/icon.ico")
main_window_width = window.winfo_screenwidth()

if main_window_width > 1400:
    main_width = 380
    height = 118
    width = 360
    box = 114
    info_frame_height = 150
    info_frame_width = 590
    player_ratio_width = 180
    label_font_size = 70
    player_font_size = 54
    window_width = 600
    window_height = 694
    status_font_size = 34
else:
    main_width = int(380*main_window_width/1920)
    height = int(118*main_window_width/1920)
    width = int(360*main_window_width/1920)
    box = int(114*main_window_width/1920)
    info_frame_height = int(150*main_window_width/1920)
    info_frame_width = int(620*main_window_width/1920)
    player_ratio_width = 130
    label_font_size = 40
    player_font_size = 44
    window_width = 450
    window_height = 500
    status_font_size = 24
    

screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()

x = (screen_width // 2) - (window_width // 2)
y = (screen_height // 2) - (window_height // 2)

window.geometry(f"{window_width}x{window_height}+{x}+{y}")
window.resizable(False, False)

info_frame = ctk.CTkFrame(window, height=info_frame_height, width=info_frame_width, fg_color="#111111", corner_radius=20)
info_frame.pack(pady=(10, 10))
info_frame.pack_propagate(False)

first_player_label = ctk.CTkLabel(info_frame, text=f"{'X'}: ", font=("Poppins", label_font_size, "bold"), )
first_player_label.pack(padx=(40, 0), side="left", anchor="center", pady=(16, 0))

first_player_score = ctk.CTkLabel(info_frame, text=f"{0}", font=("Poppins", label_font_size, "bold"), )
first_player_score.pack(side="left", anchor="center", pady=(16, 0))

second_player_score = ctk.CTkLabel(info_frame, text=f"{0}", font=("Poppins", label_font_size, "bold"), )
second_player_score.pack(padx=(0, 40), side="right", anchor="center", pady=(16, 0))

second_player_label = ctk.CTkLabel(info_frame, text=f"{'O'}: ", font=("Poppins", label_font_size, "bold"))
second_player_label.pack(side="right", anchor="center", pady=(16, 0))

game_status_label = ctk.CTkLabel(info_frame, text=f"X's turn", font=("Poppins", status_font_size, "bold"))
game_status_label.pack(side="bottom", anchor="s")

players_ratio_progress_bar = ctk.CTkProgressBar(info_frame, width=player_ratio_width, fg_color="#005688")
players_ratio_progress_bar.pack(side="left", anchor="center", expand=True, pady=(40, 0))

main_frame = ctk.CTkFrame(window, height=main_width, width=main_width, fg_color="#111111", corner_radius=20)
main_frame.pack()
main_frame.pack_propagate(False)

top_frame = ctk.CTkFrame(main_frame, height=height, width=width, fg_color="#141414")
top_frame.pack(pady=(9, 1))
top_frame.pack_propagate(False)

mid_frame = ctk.CTkFrame(main_frame, height=height, width=width, fg_color="#141414")
mid_frame.pack(pady=1)
mid_frame.pack_propagate(False)

bottom_frame = ctk.CTkFrame(main_frame, height=height, width=width, fg_color="#141414")
bottom_frame.pack(pady=1)
bottom_frame.pack_propagate(False)

current_player = "X"
i = 0
game_ended = False
mode_str_var = ctk.StringVar(value="b")
bot_busy = False


def button_action(btn):
    global current_player
    global bot_busy
    if not bot_busy:
        if btn.cget("text") == " ":
            if current_player == "X":
                btn.configure(state="disabled", fg_color="#222222")
                btn.configure(text="X")
                game_status_label.configure(text="O's turn")
                current_player = "O"
            else:
                if mode_str_var.get() != "b":
                    btn.configure(state="disabled", fg_color="#222222")
                    btn.configure(text="O")
                    game_status_label.configure(text="X's turn")
                    current_player = "X"
            blink_buttons(game_logic())
        if game_ended:
            window.after(1200, lambda: reset_game())
            current_player = "X"
            
        if mode_str_var.get() == "b" and not game_ended:
            bot_busy = True
            window.after(300, bot)


def add_buttons(frame=top_frame, fg_color="grey", text=" "):
    first_btn = ctk.CTkButton(frame, fg_color=fg_color, text=text, height=box, width=box,
                              command=lambda: button_action(first_btn), font=("Poppins", player_font_size, "bold"),
                              hover_color="#383838")
    first_btn.pack(side="left", expand=True)

    second_btn = ctk.CTkButton(frame, fg_color=fg_color, text=text, height=box, width=box,
                               command=lambda: button_action(second_btn), font=("Poppins", player_font_size, "bold"),
                               hover_color="#383838")
    second_btn.pack(side="left", expand=True)

    third_btn = ctk.CTkButton(frame, fg_color=fg_color, text=text, height=box, width=box,
                              command=lambda: button_action(third_btn), font=("Poppins", player_font_size, "bold"),
                              hover_color="#383838")
    third_btn.pack(side="left", expand=True)

    return first_btn, second_btn, third_btn


a1, a2, a3 = add_buttons()
b1, b2, b3 = add_buttons(mid_frame)
c1, c2, c3 = add_buttons(bottom_frame)

all_buttons = [a1, a2, a3, b1, b2, b3, c1, c2, c3]
winning_patterns = [(a1, a2, a3), (a1, b1, c1), (a1, b2, c3), (a2, b2, c2), (a3, b3, c3), (b1, b2, b3), (c1, c2, c3),
                    (a3, b2, c1)]


def blink_buttons(buttons: tuple, time=200, blinks_left=4):
    global game_ended
    if buttons is None:
        return
    a, b, c = buttons
    if blinks_left == 0:
        a.configure(fg_color="#1b633a")
        b.configure(fg_color="#1b633a")
        c.configure(fg_color="#1b633a")
        return
    if not blinks_left == 6:
        if a.cget("fg_color") == "#1b633a":
            a.configure(fg_color="#222222")
            b.configure(fg_color="#222222")
            c.configure(fg_color="#222222")
        else:
            a.configure(fg_color="#1b633a")
            b.configure(fg_color="#1b633a")
            c.configure(fg_color="#1b633a")

    window.after(time, blink_buttons, buttons, time, blinks_left - 1)


def replay():
    for button in all_buttons:
        button.configure(state="normal")
        button.configure(command=lambda: reset_game())


def reset_game():
    global current_player
    global bot_busy
    current_player = "X"
    global game_ended
    for button in all_buttons:
        button.configure(state="normal")
        button.configure(text=" ", fg_color="grey")
    game_ended = False
    bot_busy = False


def bot():
    global current_player
    global bot_busy

    moves_left = [button for button in all_buttons if button.cget("text") == " "]

    if not moves_left:
        return
    bot_move = random.choice(moves_left)

    bot_move.configure(state="disabled", fg_color="#222222")
    bot_move.configure(text="O")
    game_status_label.configure(text="X's turn")
    current_player = "X"

    blink_buttons(game_logic())

    if game_ended:
        window.after(1200, lambda: reset_game())
        
    bot_busy = False
    

def game_logic():
    global current_player
    global game_ended
    global all_buttons
    global i
    for first, second, third in winning_patterns:
        if first.cget("text") == second.cget("text") == third.cget("text") != " ":
            first.configure(fg_color="#1b633a")
            second.configure(fg_color="#1b633a")
            third.configure(fg_color="#1b633a")
            for button in all_buttons:
                button.configure(state="disabled")
            game_status_label.configure(text=f"'{first.cget('text')}' Won!")
            i = 0
            if first.cget("text") == "X":
                first_player_score.configure(text=int(first_player_score.cget("text")) + 1)
            else:
                second_player_score.configure(text=int(second_player_score.cget("text")) + 1)
            try:
                x = int(first_player_score.cget("text"))
                y = int(second_player_score.cget("text"))
                players_ratio_progress_bar.set(x / (x + y))
            except ZeroDivisionError:
                players_ratio_progress_bar.set(1)
            game_ended = True
            return first, second, third

    for btn in all_buttons:
        i += 1
        if btn.cget("text") != " " and i == 81:
            game_status_label.configure(text="Tie!")
            blink_buttons(tuple(all_buttons[0:3]))
            blink_buttons(tuple(all_buttons[3:6]))
            blink_buttons(tuple(all_buttons[6:9]))
            window.after(2000, reset_game)
            i = 0

    return None


if main_window_width > 1400:
    height = 130
    width = 480
    big_font = 40
    small_font = 20
    pady = 30
else:
    width = int(480*main_window_width/1920)*1.1
    height = int(130*main_window_width/1920)
    big_font = 30
    small_font = 16
    pady = 18

player_choose_frame = ctk.CTkFrame(window, height=height, width=width, fg_color="#111111")
player_choose_frame.pack(side="top", pady=(10, 0))
player_choose_frame.pack_propagate(False)

play_as_label = ctk.CTkLabel(player_choose_frame, text=f"Play as:", font=("Poppins", big_font, "bold"))
play_as_label.pack(side="left", padx=(50, 0))

pvp_box = ctk.CTkRadioButton(player_choose_frame, font=("Poppins", small_font, "bold"), text="Player vs Player", value="p",
                             variable=mode_str_var, command=reset_game)
pvp_box.pack(side="top", pady=(pady, 0), anchor="w", padx=20)

pvb_box = ctk.CTkRadioButton(player_choose_frame, font=("Poppins", small_font, "bold"), text="Player vs Bot", value="b",
                             variable=mode_str_var, command=reset_game)
pvb_box.pack(side="top", anchor="w", padx=20)

window.mainloop()