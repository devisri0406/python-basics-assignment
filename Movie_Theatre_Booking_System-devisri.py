capacity = 350
tickets_sold = 0
total_bookings = 0
rejected = 0

while tickets_sold < capacity:
  seats_available = capacity - tickets_sold
  print(f"\nSeats Available: {seats_available}")

  num = int(input("Enter the no.of tickets (0 to exit):"))

  if num == 0:
    break

  if num < 1 or num > 15:
    print("Booking limit exceeded - Max 15 tickets only")
    continue

  if tickets_sold + num > capacity:
    print("House-Full")
    rejected += 1
    continue

  valid = True
  for i in range(num):
    age = int(input(f"Enter Age of Person {i+1}:"))

    if age < 12:
      valid = False

  if not valid:
      print("BOOKING REJECTED - Age restriction")
      rejected += 1
      continue
      
  tickets_sold += num
  total_bookings += 1
  print(f"BOOKING CONFIRMED - {num} tickets")

print("\nFinal Report......")
print(f"Total Bookings: {total_bookings}")
print(f"Total Tickets Sold: {tickets_sold}")
print(f"Rejected Bookings: {rejected}")
print(f"Remaining Seats: {capacity - tickets_sold}")
