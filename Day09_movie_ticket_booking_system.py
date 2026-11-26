movies = {
    "Kantara": 150,
    "Kirik Party": 120,
    "KGF": 180,
    "Charlie 777": 150
}
print("Availble movies:")
for movie, price in movies.items():
    print(f"{movie}- Rs.{price}")
selected_movie=input("Enter the movie name you want to watch: ").strip().lower()
if selected_movie in movies:
    print(f"{selected_movie} is available!")
    print(f"Ticket price: Rs.{movies[selected_movie]}")
    num_tickets=int(input("How many tickets do you want: ")) 
    if num_tickets <=0:
       print("Please enter a valid number of tickets.")
    else:
       total=movies[selected_movie]*num_tickets 
       print("Total amount of tickets: ",total)
       if num_tickets >= 5:
           discount = total * 10 / 100
       else:
           discount = 0
       final_amount = total - discount
       print("========== BOOKING CONFIRMATION ==========")
       print(f"Movie: {selected_movie}")
       print(f"Number of tickets: {num_tickets}")
       print(f"Original amount: Rs.{total}")
       print(f"Discount: Rs.{discount}")
       print(f"Total amount: Rs.{final_amount:.2f}")
       print("Booking Status: Confirmed")
       print("==========================================")
else:
    print("Movie is not available.")


    
    
    
       
       