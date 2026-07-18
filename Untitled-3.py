books = []
wishlist = []

print("--- Welcome to Your Personal Library System ---")

while True:
    print("\nChoose an option:")
    print("1. Add a book you own")
    print("2. Add a book to your wishlist")
    print("3. Move a book from wishlist to library (Bought)")
    print("4. Remove a book you lost")
    print("5. View your lists")
    print("6. Exit")
    
    choice = input("Enter your choice (1-6): \n").strip()
    
    if choice == "1":
        own = input("Enter the name of the book you own: \n").strip()
        if own:
            books.append(own)
            print(f"Added successfully! Your list now is: {books}")
        else:
            print("PLEASE enter a valid book name.")
            
    elif choice == "2":
        wish = input("Enter the name of the book you wish to own: \n").strip()
        if wish:
            wishlist.append(wish)
            print(f"Added successfully! Your wishlist now is: {wishlist}")
        else:
            print("Please enter a valid book name.")
            
    elif choice == "3":
        ch_wish = input("Enter the name of the book you now have: \n").strip()
        if ch_wish:
            if ch_wish in wishlist:
                books.append(ch_wish)
                wishlist.remove(ch_wish)
                print(f"Success! Your list now is: {books}")
                print(f"Your wishlist now is: {wishlist}")
            else:
                print(f"Sorry, '{ch_wish}' is not in your wishlist.")
                
    elif choice == "4":
        ch_book = input("Enter the name of the book you lost: \n").strip()
        if ch_book:
            if ch_book in books:
                books.remove(ch_book)
                print(f"Success! Your library now is: {books}")
            else:
                print(f"Sorry, '{ch_book}' is not in your library.")
                
    elif choice == "5":
        print(f"Your library list: {books}")
        print(f"Your wishlist: {wishlist}")
        
    elif choice == "6":
        print("Goodbye! Thank you for using the library system.")
        break  
        
    else:
        print("Invalid choice! Please choose a number from 1 to 6.")
