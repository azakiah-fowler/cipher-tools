# usr_keyword = input("Please enter a table keyword: ")
usr_keyword = 'keyword'
usr_message = 'hello darling child'

def  prepare_plaintext(message):
	"""Prepares a plaintext message for encyphering."""
	
	message = message.upper()
	message = message.replace(' ', '')
	# print(message)
	return message
	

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


def get_user_input():
	"""Get user input for keywords and message."""
	table = input(f"Please enter the table keyword: ")
	usr_keyword = input(f"Please enter the cipher keyword: ")
	plain_message = prepare_plaintext(input(f"Please enter the plain message. Special characters or numbers are not allowed. :"))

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


def encypher():
	"""Takes plaintext and encyphers it based on a generated vigenére table."""

	(table_keyword, keyword, plaintext) = get_user_input()
	table = move_char(table_keyword)
	
	key_text = ''
	while len(key_text) < len(plaintext):	
		for char in keyword:
			if len(key_text) == len(plaintext):
				# print(len(key_text))
				# print(len(plaintext))
				break
			else:
				key_text += char

	# Convert plain character to cipher character
	# print(f"Key text: {key_text}")
	key_text = key_text.upper()
	cypher_text = ''
	count = 0
	# print(f"Plain length: {len(plaintext)}")
	while len(cypher_text) < len(plaintext):
		
		for char in plaintext:
			# issue is here at col_pos
			col_pos = find_column_character(char, table)
			# print(f"Keytext: {key_text}, Count: {count}, Length: {len(key_text)}")
			row_string = find_row_character(key_text[count], table)
			cipher_char = row_string[col_pos]
			cypher_text += cipher_char
			count +=1
	
	print(f'plain_text: {plaintext}')
	print(f'cipher_text: {cypher_text}')
		

			
	

			
# encypher(usr_keyword, prepare_plaintext(usr_message), move_char(usr_keyword))
encypher()

# print('test:')		
# print(find_row_character('H',move_char('')))
# print(find_column_character('H',move_char('')))
#print_table(move_char(''))
