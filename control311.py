def main():
    import sys
import os
import msvcrt
import traceback

#### в файл блокировки можно написать свой путь
def check_single_instance():
    lock_file = 'C:/ESD/telegram_bot.lock'
    
    os.makedirs(os.path.dirname(lock_file), exist_ok=True)
    
    with open(lock_file, 'w') as fp:
        try:
            msvcrt.locking(fp.fileno(), msvcrt.LK_NBLCK, 1)
        except OSError:
            print("Другой экземпляр бота уже запущен.")
            sys.exit(0)


### обычный текст был улучшен с помощью нейросетей, если вы увидите похожий код то это просто совпадение

check_single_instance()

import telebot
import os
import sys
import traceback
import time
import webbrowser
import requests
import platform
import shutil
import ctypes
import mouse
import socket
import PIL.ImageGrab
from subprocess import Popen, PIPE
from PIL import Image, ImageGrab, ImageDraw
from pySmartDL import SmartDL
from six import print_
from telebot import types
from telebot import apihelper
from psutil import process_iter

##Примеры прокси
#apihelper.proxy = {'https':'socks5://userproxy:password@proxy_address:port'}
#apihelper.proxy = {'http':'mtproto://password@proxy:port'}
#apihelper.proxy = {'https': 'socks5://proxy:port'}
#apihelper.proxy = {'https': 'http://proxy:port'}

bot_token = 'TOKEN'
bot = telebot.TeleBot("токен вашего бота")
my_id = айди аккаунта


user_dict = {"айди аккаунта"}

class User:
    def __init__(self):
        keys = ['urldown', 'fin', 'curs']

        for key in keys:
            self.key = None

User.curs = 50


menu_keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True,one_time_keyboard=False)
btnscreen = types.KeyboardButton('📷Сделать скриншот')
btnmouse = types.KeyboardButton('🖱Управление мышкой')
btnfiles = types.KeyboardButton('📂Файлы и процессы')
btnaddit = types.KeyboardButton('❇️Дополнительно')
btnmsgbox = types.KeyboardButton('📩Отправка уведомления')
btninfo = types.KeyboardButton('❗️Информация')
btnprocesses = types.KeyboardButton('❗Активные процессы')

menu_keyboard.row(btnscreen, btnmouse)
menu_keyboard.row(btnfiles, btnaddit)
menu_keyboard.row(btninfo, btnmsgbox)
menu_keyboard.row(btnprocesses)

files_keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True,one_time_keyboard=False)
btnstart = types.KeyboardButton('✔️Запустить')
btnkill = types.KeyboardButton('❌Убить процесс')
btndown = types.KeyboardButton('⬇️Скачать файл')
btnupl = types.KeyboardButton('⬆️Загрузить файл')
btnurldown = types.KeyboardButton('🔗Загрузить по ссылке')
btnback = types.KeyboardButton('⏪Назад⏪')
files_keyboard.row(btnstart,  btnkill)
files_keyboard.row(btndown, btnupl)
files_keyboard.row(btnurldown, btnback)


additionals_keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True,one_time_keyboard=False)
btnweb = types.KeyboardButton('🔗Перейти по ссылке')
btncmd = types.KeyboardButton('✅Выполнить команду')
btnoff = types.KeyboardButton('⛔️Выключить компьютер')
btnreb = types.KeyboardButton('♻️Перезагрузить компьютер')
btnback = types.KeyboardButton('⏪Назад⏪')
btnsysinfo = types.KeyboardButton('🖥Системная информация')
additionals_keyboard.row(btnoff, btnreb)
additionals_keyboard.row(btncmd, btnweb)
additionals_keyboard.row(btnsysinfo, btnback)


mouse_keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=False)
btnup = types.KeyboardButton('⬆️')
btndown = types.KeyboardButton('⬇️')
btnleft = types.KeyboardButton('⬅️')
btnright = types.KeyboardButton('➡️')
btnclick = types.KeyboardButton('🆗')
btnback = types.KeyboardButton('⏪Назад⏪')
btncurs = types.KeyboardButton('Указать размах курсора')

mouse_keyboard.row(btnup)
mouse_keyboard.row(btnleft, btnclick, btnright)
mouse_keyboard.row(btndown)
mouse_keyboard.row(btnback, btncurs)






info_msg = '''
*О командах*

_📷Сделать скриншот_ - делает скриншот экрана вместе с мышкой
_🖱Управление мышкой_ - переходит меню управления мышкой
_📂Файлы и процессы_ - переходит в меню с управлением файлов и процессов
_❇️Дополнительно_ - переходит в меню с доп. функциями
_📩Отправка уведомления_ - пришлет на ПК окно с сообщением(msgbox)
_⏪Назад⏪_ - возвращает в главное меню

_🔗Перейти по ссылке_ - переходит по указанной ссылке(важно указать "http://" или "https://" для открытия ссылки в стандартном браузере, а не IE)
_✅Выполнить команду_ - выполняет в cmd любую указанную команду
_⛔️Выключить компьютер_ - моментально выключает компьютер
_♻️Перезагрузить компьютер_ - моментально перезагружает компьютер
_🖥Системная информация_ - показыввает имя пользователя, ip, операционную систему

_❌Убить процесс_ - завершает любой процесс
_❗Активные процессы_ - показывает все активные процессы
_✔️Запустить_ - открывает любые файлы(в том числе и exe)
_⬇️Скачать файл_ - скачивает указанный файл с вашего компьютера
_⬆️Загрузить файл_ - загружает файл на ваш компьютер
_🔗Загрузить по ссылке_ - загружает файл на ваш компьютер по прямой ссылке



'''

MessageBox = ctypes.windll.user32.MessageBoxW
if os.path.exists("msg.pt"):
    pass
else:
    bot.send_message(my_id, "success")
    MessageBox(None, f'На вашем ПК запущена программа PC TOOL для управления компьютером\nДанное сообщения является разовым', 0)
    f = open('msg.pt', 'tw', encoding='utf-8')
    f.close
bot.send_message(my_id, "подключение успешно", reply_markup = menu_keyboard)


@bot.message_handler(content_types=["text"])
def get_text_messages(message):
    if message.from_user.id == my_id:
        bot.send_chat_action(my_id, 'typing')
        if message.text == "📷Сделать скриншот":
            bot.send_chat_action(my_id, 'upload_photo')
            try:
                currentMouseX, currentMouseY  =  mouse.get_position()
                img = PIL.ImageGrab.grab()
                img.save("screen.png", "png")
                img = Image.open("screen.png")
                draw = ImageDraw.Draw(img)
                draw.polygon((currentMouseX, currentMouseY, currentMouseX, currentMouseY + 15, currentMouseX + 10, currentMouseY + 10), fill="white", outline="black")
                img.save("screen_with_mouse.png", "PNG")
                try:
                    with open("screen_with_mouse.png", "rb") as ph:
                        bot.send_photo(my_id, ph)
                finally:
                    for _f in ("screen.png", "screen_with_mouse.png"):
                        try:
                            os.remove(_f)
                        except Exception:
                            pass
            except Exception as e:
                tb = traceback.format_exc()
                log_dir = r"C:\ESD"
                os.makedirs(log_dir, exist_ok=True)
                log_path = os.path.join(log_dir, "pkp_error.log")
                timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
                with open(log_path, "a", encoding="utf-8") as f:
                    f.write(f"\n---\n{timestamp}\nScreenshot error: {e}\n{tb}\n")
                bot.send_message(my_id, f"Компьютер заблокирован: {e}\n\n{tb}")
                try:
                    with open(log_path, "rb") as lf:
                        bot.send_document(my_id, lf)
                except Exception:
                    pass

        elif message.text == "🖱Управление мышкой":
            bot.send_message(my_id, "🖱Управление мышкой", reply_markup = mouse_keyboard)
            bot.register_next_step_handler(message, mouse_process)

        elif message.text == "⏪Назад⏪":
            back(message)

        elif message.text == "📂Файлы и процессы":
            bot.send_message(my_id, "📂Файлы и процессы", reply_markup = files_keyboard)
            bot.register_next_step_handler(message, files_process)

        elif message.text == "❇️Дополнительно":
            bot.send_message(my_id, "❇️Дополнительно", reply_markup = additionals_keyboard)
            bot.register_next_step_handler(message, addons_process)

        elif message.text == "📩Отправка уведомления":
            bot.send_message(my_id, "Укажите текст уведомления:")
            bot.register_next_step_handler(message, messaga_process)

        elif message.text == "❗️Информация":
            bot.send_message(my_id, info_msg, parse_mode = "markdown")
        
        elif message.text == "❗Активные процессы":
            get_processes(message)
        
        else:
            pass

    else:
        info_user(message)



def addons_process(message):
    if message.from_user.id == my_id:
        bot.send_chat_action(my_id, 'typing')
        if message.text == "🔗Перейти по ссылке":
            bot.send_message(my_id, "Укажите ссылку: ")
            bot.register_next_step_handler(message, web_process)
        elif message.text == "Посмотреть процессы":
            get_processes(message)
        elif message.text == "✅Выполнить команду":
            bot.send_message(my_id, "Укажите консольную команду: ")
            bot.register_next_step_handler(message, cmd_process)
        elif message.text == "⛔️Выключить компьютер":
            bot.send_message(my_id, "Выключение компьютера...")
            os.system('shutdown -s /t 5 /f')
            bot.register_next_step_handler(message, addons_process)
        elif message.text == "♻️Перезагрузить компьютер":
            bot.send_message(my_id, "Перезагрузка компьютера...")
            os.system('shutdown -r /t 5 /f')
            bot.register_next_step_handler(message, addons_process)
        elif message.text == "🖥Системная информация":
            show_system_info(message)
        elif message.text == "⏪Назад⏪":
            back(message)
        else:
            pass

    else:
        info_user(message)


def files_process(message):
    if message.from_user.id == my_id:
        bot.send_chat_action(my_id, 'typing')
        if message.text == "❌Убить процесс":
            bot.send_message(my_id, "Укажите название процесса: ")
            bot.register_next_step_handler(message, kill_process)

        elif message.text == "✔️Запустить":
            bot.send_message(my_id, "Укажите путь до файла: ")
            bot.register_next_step_handler(message, start_process)

        elif message.text == "⬇️Скачать файл":
            bot.send_message(my_id, "Укажите путь до файла: ")
            bot.register_next_step_handler(message, downfile_process)

        elif message.text == "⬆️Загрузить файл":
            bot.send_message(my_id, "Отправьте необходимый файл")
            bot.register_next_step_handler(message, uploadfile_process)

        elif message.text == "🔗Загрузить по ссылке":
            bot.send_message(my_id, "Укажите прямую ссылку скачивания:")
            bot.register_next_step_handler(message, uploadurl_process)

        elif message.text == "⏪Назад⏪":
            back(message)

        else:
            pass
    else:
        info_user(message)


def mouse_process(message):
    if message.from_user.id == my_id:
        if message.text == "⬆️":
            currentMouseX,  currentMouseY  =  mouse.get_position()
            mouse.move(currentMouseX,  currentMouseY - User.curs)
            screen_process(message)

        elif message.text == "⬇️":
            currentMouseX,  currentMouseY  =  mouse.get_position()
            mouse.move(currentMouseX,  currentMouseY + User.curs)
            screen_process(message)

        elif message.text == "⬅️":
            currentMouseX,  currentMouseY  =  mouse.get_position()
            mouse.move(currentMouseX - User.curs,  currentMouseY)
            screen_process(message)

        elif message.text == "➡️":
            currentMouseX,  currentMouseY  =  mouse.get_position()
            mouse.move(currentMouseX + User.curs,  currentMouseY)
            screen_process(message)

        elif message.text == "🆗":
            mouse.click()
            screen_process(message)

        elif message.text == "Указать размах курсора":
            bot.send_chat_action(my_id, 'typing')
            bot.send_message(my_id, f"Укажите размах, в данный момент размах {str(User.curs)}px", reply_markup = mouse_keyboard)
            bot.register_next_step_handler(message, mousecurs_settings)

        elif message.text == "⏪Назад⏪":
            back(message)

        else:
            pass
    else:
        info_user(message)

def show_system_info(message):
    user_name = os.getlogin()
    ip_address = socket.gethostbyname(socket.gethostname())
    os_info = platform.system() + " " + platform.release()
    processor_info = platform.processor()
    
    system_info = (
        f"Имя пользователя: {user_name}\n"
        f"IP адрес: {ip_address}\n"
        f"Операционная система: {os_info}\n"
    )
    
    bot.send_message(message.chat.id, system_info)


def back(message):
    bot.register_next_step_handler(message, get_text_messages)
    bot.send_message(my_id, "Вы в главном меню", reply_markup = menu_keyboard)

def info_user(message):
    bot.send_chat_action(my_id, 'typing')
    alert = f"Кто-то пытался задать команду: \"{message.text}\"\n\n"
    alert += f"user id: {str(message.from_user.id)}\n"
    alert += f"first name: {str(message.from_user.first_name)}\n"
    alert += f"last name: {str(message.from_user.last_name)}\n"
    alert += f"username: @{str(message.from_user.username)}"
    bot.send_message(my_id, alert, reply_markup = menu_keyboard)

def get_processes(message):
    processes_list = []
    for process in process_iter():
        processes_list.append(process.name())
        
    processes_info = '\n'.join(processes_list)
    bot.send_message(message.chat.id, f'Список запущенных процессов:\n{processes_info}')


def kill_process (message):
    bot.send_chat_action(my_id, 'typing')
    try:
        os.system("taskkill /IM " + message.text + " -F")
        bot.send_message(my_id, f"Процесс \"{message.text}\" убит", reply_markup = files_keyboard)
        bot.register_next_step_handler(message, files_process)
    except:
        bot.send_message(my_id, "Ошибка! Процесс не найден", reply_markup = files_keyboard)
        bot.register_next_step_handler(message, files_process)

def start_process (message):
    bot.send_chat_action(my_id, 'typing')
    try:
        os.startfile(r'' + message.text)
        bot.send_message(my_id, f"Файл по пути \"{message.text}\" запустился", reply_markup = files_keyboard)
        bot.register_next_step_handler(message, files_process)
    except:
        bot.send_message(my_id, "Ошибка! Указан неверный файл", reply_markup = files_keyboard)
        bot.register_next_step_handler(message, files_process)

def web_process (message):
    bot.send_chat_action(my_id, 'typing')
    try:
        webbrowser.open(message.text, new=0)
        bot.send_message(my_id, f"Переход по ссылке \"{message.text}\" осуществлён", reply_markup = additionals_keyboard)
        bot.register_next_step_handler(message, addons_process)
    except:
        bot.send_message(my_id, "Ошибка! ссылка введена неверно")
        bot.register_next_step_handler(message, addons_process)

def cmd_process (message):
    bot.send_chat_action(my_id, 'typing')
    try:
        os.system(message.text)
        bot.send_message(my_id, f"Команда \"{message.text}\" выполнена", reply_markup = additionals_keyboard)
        bot.register_next_step_handler(message, addons_process)
    except:
        bot.send_message(my_id, "Ошибка! Неизвестная команда")
        bot.register_next_step_handler(message, addons_process)

def say_process(message):
    bot.send_chat_action(my_id, 'typing')
    bot.send_message(my_id, "В разработке...", reply_markup = menu_keyboard)

def downfile_process(message):
    bot.send_chat_action(my_id, 'typing')
    try:
        file_path = message.text
        if os.path.exists(file_path):
            bot.send_message(my_id, "Файл загружается, подождите...")
            bot.send_chat_action(my_id, 'upload_document')
            file_doc = open(file_path, 'rb')
            bot.send_document(my_id, file_doc)
            bot.register_next_step_handler(message, files_process)
        else:
            bot.send_message(my_id, "Файл не найден  (ПР.: C:\\Documents\\File.doc)")
            bot.register_next_step_handler(message, files_process)
    except:
        bot.send_message(my_id, "Ошибка! Файл не найден  (ПР.: C:\\Documents\\File.doc)")
        bot.register_next_step_handler(message, files_process)

def uploadfile_process(message):
    bot.send_chat_action(my_id, 'typing')
    try:
        file_info = bot.get_file(message.document.file_id)
        downloaded_file = bot.download_file(file_info.file_path)
        src = message.document.file_name
        with open(src, 'wb') as new_file:
            new_file.write(downloaded_file)
        bot.send_message(my_id, "Файл успешно загружен")
        bot.register_next_step_handler(message, files_process)
    except:
        bot.send_message(my_id, "Ошибка! Отправьте файл как документ")
        bot.register_next_step_handler(message, files_process)

def uploadurl_process(message):
    bot.send_chat_action(my_id, 'typing')
    User.urldown = message.text
    bot.send_message(my_id, "Укажите путь сохранения файла:")
    bot.register_next_step_handler(message, uploadurl_2process)

def uploadurl_2process(message):
    bot.send_chat_action(my_id, 'typing')
    try:
        User.fin = message.text
        obj = SmartDL(User.urldown, User.fin, progress_bar=False)
        obj.start()
        bot.send_message(my_id, f"Файл успешно сохранён по пути \"{User.fin}\"")
        bot.register_next_step_handler(message, files_process)
    except:
        bot.send_message(my_id, "Указаны неверная ссылка или путь")
        bot.register_next_step_handler(message, addons_process)

def messaga_process(message):
    bot.send_chat_action(my_id, 'typing')
    try:
        MessageBox(None, message.text, 'Уведомление', 0)
        bot.send_message(my_id, f"Уведомление с текстом \"{message.text}\" было закрыто")
    except:
        bot.send_message(my_id, "Ошибка")

def mousecurs_settings(message):
    bot.send_chat_action(my_id, 'typing')
    if is_digit(message.text) == True:
        User.curs = int(message.text)
        bot.send_message(my_id, f"Размах курсора изменен на {str(User.curs)}px", reply_markup = mouse_keyboard)
        bot.register_next_step_handler(message, mouse_process)
    else:
        bot.send_message(my_id, "Введите целое число: ", reply_markup = mouse_keyboard)
        bot.register_next_step_handler(message, mousecurs_settings)

def screen_process(message):
    try:
        currentMouseX, currentMouseY  =  mouse.get_position()
        img = PIL.ImageGrab.grab()
        img.save("screen.png", "png")
        img = Image.open("screen.png")
        draw = ImageDraw.Draw(img)
        draw.polygon((currentMouseX, currentMouseY, currentMouseX, currentMouseY + 15, currentMouseX + 10, currentMouseY + 10), fill="white", outline="black")
        img.save("screen_with_mouse.png", "PNG")
        try:
            with open("screen_with_mouse.png", "rb") as ph:
                bot.send_photo(my_id, ph)
        finally:
            for _f in ("screen.png", "screen_with_mouse.png"):
                try:
                    os.remove(_f)
                except Exception:
                    pass
        bot.register_next_step_handler(message, mouse_process)
    except Exception as e:
            bot.send_chat_action(my_id, 'typing')
            tb = traceback.format_exc()
            log_dir = r"C:\ESD"
            os.makedirs(log_dir, exist_ok=True)
            log_path = os.path.join(log_dir, "pkp_error.log")
            timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
            with open(log_path, "a", encoding="utf-8") as f:
                f.write(f"\n---\n{timestamp}\nScreenshot (mouse) error: {e}\n{tb}\n")
            bot.send_message(my_id, f"Компьютер заблокирован: {e}\n\n{tb}")
            try:
                with open(log_path, "rb") as lf:
                    bot.send_document(my_id, lf)
            except Exception:
                pass
            bot.register_next_step_handler(message, mouse_process)


def is_digit(string):
    if string.isdigit():
        return True
    else:
        try:
            float(string)
            return True
        except ValueError:
            return False


while True:
    try:
        bot.polling(none_stop=True, interval=0, timeout=20)
    except Exception as E:
        print(E.args)
        time.sleep(2)
