class Library {

    String bookName;
    int bookId;

    void addBook(String name, int id) {
        bookName = name;
        bookId = id;
        System.out.println("Book Added Successfully");
    }

    void displayBook() {
        System.out.println("Book ID: " + bookId);
        System.out.println("Book Name: " + bookName);
    }

    public static void main(String[] args) {
        Library lib = new Library();
        lib.addBook("Java Programming", 101);
        lib.displayBook();
    }
}