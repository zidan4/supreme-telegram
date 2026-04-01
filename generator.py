def square_number( nums ):
  for i in nums:
    yield ( i * i )

sq = square_number([1,2,3,4,5])

for s in sq:
  print(s)

sl = ( x * x for x in [1,2,3,4,5] )
for y in sl:
  print(y)
