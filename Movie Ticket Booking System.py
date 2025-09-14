def book_seat(seats,seat_num):
    if seat_num in seats:
        print(f"seat {seat_num} is alread booked")
    else:
        seats.append(seat_num)
def remove_seat(seats,seat_num):
    if seat_num in seats:
        seats.remove(seat_num)
    else:
        print(f"seat {seat_num} is not booked yet")
total_seat=10
booked_Seats=[2, 5, 7]
book_seat_num=3
cancel_seat_num=5
book_seat(booked_Seats,book_seat_num)
remove_seat(booked_Seats,remove_seat)
available_seats=[seat for seat in range(1,total_seat+1) if seat not in booked_Seats]
print("Available seats:",available_seats)