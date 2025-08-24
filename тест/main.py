
# from main import Human
import telebot
import config
from bot_logic  import gen_pass
import random
class MyBOT:
    def __init__(self, token=config.TOKEN):
        self.bot = telebot.TeleBot(token)
                
        @self.bot.message_handler(commands=['start'])
        def message_start(message):
            self.bot.reply_to(message, 'Привет! Напишите /help что бы узнать мои команды')

        @self.bot.message_handler(commands=['help'])
        def message_start(message):
            self.bot.reply_to(message, 'Мои команды:/start, /help')
        @self.bot.message_handler(commands=['password'])
        def test(message):
            self.bot.reply_to(message, gen_pass(10))
        @self.bot.message_handler(commands=['fact'])
        def fact(message):
            facts = [
                "Интересный факт: Медведи гризли могут пробежать 100 метров быстрее, чем вы можете прочитать это предложение.",
                "Интересный факт: Бамбук может вырасти на 91 сантиметр за 24 часа.",
                "Интересный факт: Осьминоги имеют три сердца.",
                "Интересный факт: Мед может храниться вечно без порчи.",
                "Интересный факт: У отпечатков носа собаки уникальны, как отпечатки пальцев человека.",
                "Интересный факт: Венера - единственная планета в Солнечной системе, которая вращается по часовой стрелке.",
                "Интересный факт: Клеопатра жила ближе к появлению iPhone, чем к постройке пирамид.",
                "Интересный факт: У морских выдр есть карман в коже, в котором они хранят свои любимые камни.",
                "Интересный факт: Сердце синего кита настолько большое, что человек может проплыть по его артериям.",
                "Интересный факт: Существует вид медуз, Turritopsis nutricula, который потенциально бессмертен."
            ]
            random_fact = random.choice(facts)
            self.bot.reply_to(message, random_fact)
    def run(self):
        self.bot.infinity_polling()

if __name__ == '__main__':
    mybot = MyBOT()
    mybot.run()