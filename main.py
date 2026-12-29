from logging import root

from kivy.app import App
from kivy.uix.label import Label
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label


WIN_LINES = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),  
    (0, 3, 6), (1, 4, 7), (2, 5, 8),  
    (0, 4, 8), (2, 4, 6),             
]

COLOURS = {
    'X': (43, 80, 227, 1),
    'O': (227, 43, 147, 1),
}

class NoughtAndCrossApp(App):
    def build(self):
        self.player = 'X'
        self.score = {'X': 0, 'O': 0}
        
        root = BoxLayout(orientation='vertical', padding=10, spacing=10)
        self.status = Label(text="Player X's turn", font_size=48)
        root.add_widget(self.status)
        
        self.score_label = Label(text="Score - X: 0 | O: 0", font_size=36)
        root.add_widget(self.score_label)
        
        grid = GridLayout(cols=3, spacing=5, size_hint=(1, 0.8))
        
        self.buttons = []
        for i in range(9):
            button = Button(font_size=64)
            self.buttons.append(button)
            grid.add_widget(button)
            button.bind(on_press=self.make_move)
        
        root.add_widget(grid)
        
        
        restart = Button(text="Restart", size_hint=(1, 0.2), font_size=36)
        restart.bind(on_press=self.new_game)
        root.add_widget(restart)
        
        new_game_button = Button(text="New Game", size_hint=(1, 0.2), font_size=36)
        new_game_button.bind(on_press=self.next_game)
        root.add_widget(new_game_button)
        
        
        return root
    
    def make_move(self, button):
        if button.text or self.check_winner():
            return
        
        button.text = self.player
        button.color = COLOURS[self.player]
        
        if self.check_winner():
            self.status.text = f"Player {self.player} wins!"
            self.score[self.player] += 1
            self.score_label.text = f"Score - X: {self.score['X']} | O: {self.score['O']}"
        elif all(b.text for b in self.buttons):
            self.status.text = "It's a draw!"
        else:  
            self.player = 'O' if self.player == 'X' else 'X'
            self.status.text = f"Player {self.player}'s turn"
            
    def check_winner(self):
        for a, b, c in WIN_LINES:
            first = self.buttons[a].text
            if first and first == self.buttons[b].text == self.buttons[c].text:
                return True
        return False
    
    def new_game(self, _button):
        self.player = 'X'
        self.status.text = "Player X's turn"
        for button in self.buttons:
            button.text = ""
            
    def next_game(self, _button):
        self.score = {'X': 0, 'O': 0}
        self.score_label.text = "Score - X: 0 | O: 0"
        for button in self.buttons:
            button.text = ""            
    
    
if __name__ == "__main__":
    NoughtAndCrossApp().run()
