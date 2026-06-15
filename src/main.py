from textnode import TextNode, TextType

def main():
    temp = TextNode("temp", TextType.LINK, "url")
    print(temp)
    
if __name__ == "__main__":
    main()