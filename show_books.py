print('Library Catalog')
print('=' * 50)

books_found = False

with open('books.txt', 'r') as f:
    for line in f:
        print(line.strip())
        books_found = True

if not books_found:
    print('The catalog is empty. Add some books!')
