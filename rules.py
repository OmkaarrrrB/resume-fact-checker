import re
ROLE_WORDS = ["led","managed","headed","directed"]

def rule_check(original,rewrite):
	flags=[]
	# rule 1 for new numbers
	old_numbers = re.findall(r"\d+",original) #one or more digits together
	new_numbers = re.findall(r"\d+",rewrite)
	
	for number in new_numbers:
		if number not in old_numbers:
			flags.append(number)
	
	# rule 2 for new capitalised words , often any tool
	old_words=re.findall(r"[a-z]+",original.lower())
	new_words=re.findall(r"[A-Za-z]+",rewrite)
	
	for word in new_words[1:]:
		if word[0].isupper() and word.lower() not in old_words:
			flags.append(word)
	
	# rule 3 for words that claim bigger role
	for word in new_words:
		if word.lower() in ROLE_WORDS and word.lower() not in old_words:
			flags.append(word)

	
	return flags

if __name__ == "__main__":
    print(rule_check("Helped test a web app.", "Led testing of a web app using Streamlit."))