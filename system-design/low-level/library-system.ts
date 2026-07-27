/**
 * Library Management System — Low-Level Design
 *
 * Requirements:
 * - Books, members, librarians
 * - Borrow / return workflow with due dates
 * - Fine calculation (Rs.5/day late)
 * - Search by title, author, ISBN
 * - Reservation system for checked-out books
 *
 * ┌──────────────────────────────────────────────────────┐
 * │                    Class Diagram                     │
 * └──────────────────────────────────────────────────────┘
 *
 * ┌──────────┐     ┌──────────────┐     ┌───────────┐
 * │  Book    │     │   Member    │     │ Librarian │
 * │──────────│     │─────────────│     │───────────│
 * │ isbn     │     │ id          │     │ id        │
 * │ title    │     │ name        │     │ name      │
 * │ author   │     │ borrowed    │     │ employeeId│
 * │ copies   │     │ finesOwed   │     │ addBook() │
 * │ avail    │     ├─────────────┤     │ removeBook│
 * └────┬─────┘     │ borrowBook()│     └───────────┘
 *      │           │ returnBook()│
 *      │           │ payFine()   │
 *      │           └─────────────┘
 *      │
 * ┌────┴──────────────┐     ┌────────────┐
 * │ BorrowRecord      │     │ Library    │
 * │───────────────────│     │────────────│
 * │ id, book, member  │     │ books[]    │
 * │ borrowDate        │     │ members[]  │
 * │ dueDate           │     │ records[]  │
 * │ returnDate?       │     │ reservations│
 * │ fine?             │     │ search()   │
 * └───────────────────┘     │ borrow()   │
 *                           │ return()   │
 *                           └────────────┘
 */

interface BookDetails {
  isbn: string;
  title: string;
  author: string;
  totalCopies: number;
}

class Book {
  public availableCopies: number;

  constructor(public readonly details: BookDetails) {
    this.availableCopies = details.totalCopies;
  }

  get isbn(): string {
    return this.details.isbn;
  }
  get title(): string {
    return this.details.title;
  }
  get author(): string {
    return this.details.author;
  }
}

class Member {
  public finesOwed = 0;
  private borrowed: Set<string> = new Set();

  constructor(
    public readonly id: string,
    public readonly name: string
  ) {}

  canBorrow(): boolean {
    return this.finesOwed === 0 && this.borrowed.size < 5;
  }

  borrowBook(isbn: string): void {
    this.borrowed.add(isbn);
  }

  returnBook(isbn: string): void {
    this.borrowed.delete(isbn);
  }

  payFine(amount: number): void {
    this.finesOwed = Math.max(0, this.finesOwed - amount);
  }
}

class Librarian {
  constructor(
    public readonly id: string,
    public readonly name: string,
    public readonly employeeId: string
  ) {}
}

class BorrowRecord {
  public returnDate: Date | null = null;
  public fine: number | null = null;
  public readonly borrowDate = new Date();
  public readonly dueDate: Date;

  constructor(
    public readonly id: string,
    public readonly book: Book,
    public readonly member: Member
  ) {
    this.dueDate = new Date(
      this.borrowDate.getTime() + 14 * 86400000
    );
  }

  calculateFine(): number {
    if (!this.returnDate) return 0;
    const daysLate = Math.max(
      0,
      Math.floor(
        (this.returnDate.getTime() - this.dueDate.getTime()) /
          86400000
      )
    );
    return daysLate * 5;
  }
}

interface Reservation {
  member: Member;
  book: Book;
  reservedAt: Date;
}

class Library {
  private books: Map<string, Book> = new Map();
  private members: Map<string, Member> = new Map();
  private records: BorrowRecord[] = [];
  private reservations: Reservation[] = [];
  private recordCounter = 0;

  addBook(book: Book): void {
    this.books.set(book.isbn, book);
  }

  registerMember(member: Member): void {
    this.members.set(member.id, member);
  }

  searchByTitle(query: string): Book[] {
    const lower = query.toLowerCase();
    return Array.from(this.books.values()).filter((b) =>
      b.title.toLowerCase().includes(lower)
    );
  }

  searchByAuthor(query: string): Book[] {
    const lower = query.toLowerCase();
    return Array.from(this.books.values()).filter((b) =>
      b.author.toLowerCase().includes(lower)
    );
  }

  searchByIsbn(isbn: string): Book | undefined {
    return this.books.get(isbn);
  }

  borrowBook(memberId: string, isbn: string): BorrowRecord {
    const member = this.members.get(memberId);
    if (!member) throw new Error("Member not found");
    const book = this.books.get(isbn);
    if (!book) throw new Error("Book not found");
    if (!member.canBorrow())
      throw new Error("Member cannot borrow (fines or limit)");
    if (book.availableCopies === 0) {
      this.reservations.push({
        member,
        book,
        reservedAt: new Date(),
      });
      throw new Error("No copies available. Reservation made.");
    }

    book.availableCopies--;
    member.borrowBook(isbn);
    const record = new BorrowRecord(
      `BR-${++this.recordCounter}`,
      book,
      member
    );
    this.records.push(record);
    return record;
  }

  returnBook(recordId: string): number {
    const record = this.records.find((r) => r.id === recordId);
    if (!record) throw new Error("Record not found");
    if (record.returnDate) throw new Error("Already returned");

    record.returnDate = new Date();
    record.fine = record.calculateFine();
    record.book.availableCopies++;
    record.member.returnBook(record.book.isbn);
    record.member.finesOwed += record.fine;

    // Fulfill next reservation
    const idx = this.reservations.findIndex(
      (r) => r.book.isbn === record.book.isbn
    );
    if (idx !== -1) {
      const res = this.reservations[idx];
      this.reservations.splice(idx, 1);
      console.log(
        `Notifying ${res.member.name}: ${record.book.title} is now available`
      );
    }

    return record.fine;
  }
}

// Demo
const lib = new Library();
lib.addBook(
  new Book({
    isbn: "978-0",
    title: "Clean Code",
    author: "Robert C. Martin",
    totalCopies: 2,
  })
);
lib.addBook(
  new Book({
    isbn: "978-1",
    title: "Design Patterns",
    author: "Gang of Four",
    totalCopies: 1,
  })
);

const alice = new Member("M1", "Alice");
const bob = new Member("M2", "Bob");
lib.registerMember(alice);
lib.registerMember(bob);

console.log("Search:", lib.searchByTitle("clean").length, "results");
const r1 = lib.borrowBook("M1", "978-1");
lib.borrowBook("M2", "978-0");
lib.borrowBook("M1", "978-0");
console.log("Active borrows: 3");

const fine = lib.returnBook(r1.id);
console.log(`Fine for late return: Rs.${fine}`);
alice.payFine(fine);
console.log(`Alice fines after pay: Rs.${alice.finesOwed}`);
