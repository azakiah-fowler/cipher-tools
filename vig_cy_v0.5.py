def  prepare_plaintext(message):
   """Prepares a plaintext message for encyphering."""
  
   message = message.upper()
   message = message.replace(' ', '')
   return message

def double_sort(word):
	"""Sorts a word and removes double letters"""
	word_set = set(word)
	word_list = list(word_set)
	output = ''

	count =0
	while count < len(word_list):
		for char in word:
			if char in word_set:
				word_list.remove(char)
				word_list.insert(count, char)
			count +=1
	for char in word_list:
		output += char
	return output

def move_char(keyword=''):
   """Generates caesar cipher strings according to the keyword"""
   
   key_list = list(keyword.upper())
   alphabet = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
   char_list = list(alphabet)
  
   count = 0
   while count < len(key_list):
       for char in key_list:
           if char in alphabet:
               char_list.remove(char)
               char_list.insert(count, char)
           count += 1
  
   string_list = []
   count = 0
   string = ''
  
   for char in char_list:
       string += char
   string_list.append(string)
  
   while count < 25:
       string = ''
       item = char_list.pop(0)
       char_list.append(item)
       for char in char_list:
           string += char
       count += 1
       string_list.append(string)

   return string_list


def get_user_input(action_type):
	"""Get user input for keywords and message."""
	if action_type == 'encipher':
		table = double_sort(input(f"Please enter the table keyword: "))
		usr_keyword = double_sort(input(f"Please enter the cipher keyword: "))
		plain_message = prepare_plaintext(input(f"Please enter the plain message. Special characters or numbers are not allowed.\n> "))
	elif action_type == 'decipher':
		table = double_sort(input(f"Please enter the table keyword: "))
		usr_keyword = double_sort(input(f"Please enter the cipher keyword: "))
		plain_message = prepare_plaintext(input(f"Please enter the cryptogram. Special characters or numbers are not allowed. \n> "))
	parameters = (table, usr_keyword, plain_message)
	return parameters


def print_table(list):
   """Prints a vigenére table"""
   for item in list:
       print(item)


def find_column_character(character, table):
   """Find a column identifier and return the index number"""
   table_header = table[0]
   # print(table_header)
   for char in table_header:
       if char == character:
           column_number = table_header.index(char)
           # print(f"column number: {column_number}")
           return column_number
              

def find_row_character(character, table):
   """Find a row identifier in the table."""  
   for s_list in table:
       if s_list[0] == character:
           working_list = s_list
           return working_list


def encipher():
   """Takes plaintext and encrypts it based on a generated vigenére table."""

   (table_keyword, keyword, plaintext) = get_user_input('encipher')
   table = move_char(table_keyword)
  
   key_text = ''
   while len(key_text) < len(plaintext):  
       for char in keyword:
           if len(key_text) == len(plaintext):
               break
           else:
               key_text += char


   # Convert plain character to cipher character
   key_text = key_text.upper()
   cypher_text = ''
   count = 0
   while len(cypher_text) < len(plaintext):
      
       for char in plaintext:
           # issue is here at col_pos
           col_pos = find_column_character(char, table)
           # print(f"Keytext: {key_text}, Count: {count}, Length: {len(key_text)}")
           row_string = find_row_character(key_text[count], table)
           cipher_char = row_string[col_pos]
           cypher_text += cipher_char
           count +=1
  
   print(f'plaintext: {plaintext}')
   print(f'cryptogram: {cypher_text}')
      

def decipher():
	"""Takes plaintext and deciphers it based on a generated vigenére table."""

	(table_keyword, keyword, cryptogram) = get_user_input('decipher')
	table = move_char(table_keyword)
	key_text = ''
	
	while len(key_text) < len(cryptogram):  
		for char in keyword:
			if len(key_text) == len(cryptogram):
				break
			else:
				key_text += char

	key_text = key_text.upper()
	plaintext = ''
	count = 0
	column_header = table[0]
	rows = []

	while len(plaintext) < len(cryptogram):
		for char in cryptogram:
			key_pos = key_text[count]
			row = find_row_character(key_pos, table)
			crypt_pos = row.index(char)
			plain_char = column_header[crypt_pos]
			plaintext += plain_char
			count +=	1
	print(plaintext)
	
	print(f'cryptogram: {cryptogram}')			
	print(f'plaintext: {plaintext}')
	
def run_program():
	print('- vigcy_v0.4 -')
	command = input(f"Encrypt or Decrypt? (e/d)\n>  ")
	waiting = True
	while waiting:
		match command.lower():
			case 'q':
				waiting = False
			case 'decrypt':
				decipher()
				waiting = False
			case 'd':
				decipher()
				waiting = False
			case 'encrypt':
				encipher()
				waiting = False
			case 'e':
				encipher()
				waiting = False
			case _:
				print('Not understood, please try again.')
				command = input(f"Encrypt or Decrypt? (e/d)\n> ")
				

run_program()
