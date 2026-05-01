def rewrite(text,emotion):  
    replacements={
        "bad":"unpleasant",
        "fail":"did not succeed",
        "problem":"issue"
    }
    for k, v in replacements.items():
        text=text.replace(k, v)
    tones={
        "happy":"It is good to note that",
        "sad":"It is unfortunate that",
        "angry":"It is frustrating that",
        "formal":"It is observed that",
        "friendly":"You may be interested to know that"
    }
    return tones.get(emotion, "") + " " + text
s =input("Enter sentence:")
e =input("Enter emotion:")
print("\nRewritten Sentence:")
print(rewrite(s, e))
