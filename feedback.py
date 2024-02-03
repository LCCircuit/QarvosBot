import telebot

bot = telebot.TeleBot('6451835913:AAHGP4CtMcBMH4QOk963EVbmNlU7n5sjvVc')

@bot.message_handler(commands=['start'])
def start(message):
	if message.chat.type in ['private']:
		if message.from_user.id == 1110913967:
			pass
		else:
			bot.send_message(message.chat.id, f"Hi {message.from_user.first_name}!\nI am a message bot that can connect you and @Qarvos.Send your message to @Qarvos via /send and wait for response!\nExample:\n<code>/send Hi.I am an user!</code>", parse_mode = 'HTML')
	else:
		bot.send_message(message.chat.id, "This bot doesn't work on groups and channels.Go to PM.")
@bot.message_handler(commands=['send'])
def start(message):
  try:
    if message.chat.type in ['private']:
      text = message.text.split(" ")
      length = len(text)
      if length > 1:
        msg = " ".join(text[1: length])
        bot.send_message(message.chat.id, "Your message sent to @Qarvos! Wait for response...")
        bot.send_message(1110913967, f"New message!\nName: {message.from_user.first_name} {message.from_user.last_name}\nUsername: {message.from_user.username}\nID: <code>{message.from_user.id}</code>\nMessage: {msg}", parse_mode = 'HTML')
      else:
        bot.send_message(message.chat.id, "Please send /send command with your message to @Qarvos.")
    else:
      bot.send_message(message.chat.id, "This bot doesn't work on groups and channels.Go to PM.")
  except Exception as e:
    bot.send_message(message.chat.id, e)

@bot.message_handler(commands=['sendto'])
def sendto(message):
	if message.chat.type in ['private']:
		if message.from_user.id == 1110913967:
			texter = message.text.split(" ")
			long = len(texter)
			id = int(texter[1])
			des = " ".join(texter[2: long])
			bot.send_message(id, f"Hi again! You have a message from @Qarvos!\nMessage: {des}")
		else:
			pass
	else:
		bot.send_message(message.chat.id, "This bot doesn't work on groups and channels.Go to PM.")
	
print("Bot works!")
bot.infinity_polling()