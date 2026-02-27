import java.io.*;
import java.util.*;

class Medicine implements Serializable {
    private static final long serialVersionUID = 1L;
    String name;
    String company;
    float price;
    String expDate;
    int mg;
    int quantity;

    public Medicine(String name, String company, float price, String expDate, int mg, int quantity) {
        this.name = name;
        this.company = company;
        this.price = price;
        this.expDate = expDate;
        this.mg = mg;
        this.quantity = quantity;
    }

    @Override
    public String toString() {
        return String.format("%-20s %-20s %-10s %-8.2f %-5d %-5d", name, company, expDate, price, mg, quantity);
    }
}

public class PharmacyManagement {
    private static final String FILE_NAME = "medicines.dat";

    public static void main(String[] args) {
        menu();
    }

    public static void menu() {
        Scanner scanner = new Scanner(System.in);
        while (true) {
            System.out.println("\nCS Pharmacy Medicine Record");
            System.out.println("1. Add a new medicine in record.");
            System.out.println("2. View all available medicines.");
            System.out.println("3. Search a medicine.");
            System.out.println("4. Delete a medicine from record.");
            System.out.println("5. Exit.");
            System.out.print("Enter your choice: ");
            int choice = scanner.nextInt();
            scanner.nextLine(); // Consume newline

            if (choice == 1) {
                addMedicine(scanner);
            } else if (choice == 2) {
                viewMedicines();
            } else if (choice == 3) {
                searchMedicine(scanner);
            } else if (choice == 4) {
                deleteMedicine(scanner);
            } else if (choice == 5) {
                System.out.println("Thank you for using CS Pharmacy Management System!");
                scanner.close();
                System.exit(0);
            } else {
                System.out.println("Invalid Input! Please try again.");
            }
        }
    }

    public static void addMedicine(Scanner scanner) {
        try (ObjectOutputStream oos = new ObjectOutputStream(new FileOutputStream(FILE_NAME, true))) {
            System.out.print("Enter medicine name: ");
            String name = scanner.nextLine();
            System.out.print("Enter company name: ");
            String company = scanner.nextLine();
            System.out.print("Enter price: ");
            float price = scanner.nextFloat();
            scanner.nextLine(); // Consume newline
            System.out.print("Enter expiry date: ");
            String expDate = scanner.nextLine();
            System.out.print("Enter MG: ");
            int mg = scanner.nextInt();
            System.out.print("Enter quantity: ");
            int quantity = scanner.nextInt();
            scanner.nextLine(); // Consume newline

            Medicine medicine = new Medicine(name, company, price, expDate, mg, quantity);
            oos.writeObject(medicine);

            System.out.println("Medicine added successfully!");
        } catch (IOException e) {
            System.err.println("Error saving medicine: " + e.getMessage());
        }
    }

    public static void viewMedicines() {
        try (ObjectInputStream ois = new ObjectInputStream(new FileInputStream(FILE_NAME))) {
            System.out.printf("%-20s %-20s %-10s %-8s %-5s %-5s\n", "Name", "Company", "Exp Date", "Price", "MG", "Qty");
            System.out.println("----------------------------------------------------------------------");
            while (true) {
                Medicine medicine = (Medicine) ois.readObject();
                System.out.println(medicine);
            }
        } catch (EOFException e) {
            // End of file reached
        } catch (IOException | ClassNotFoundException e) {
            System.err.println("Error reading medicines: " + e.getMessage());
        }
    }

    public static void searchMedicine(Scanner scanner) {
        System.out.println("1. Search by medicine name.");
        System.out.println("2. Search by company name.");
        System.out.print("Enter your choice: ");
        int choice = scanner.nextInt();
        scanner.nextLine(); // Consume newline

        System.out.print("Enter search term: ");
        String searchTerm = scanner.nextLine();
 boolean found = false;
        try (ObjectInputStream ois = new ObjectInputStream(new FileInputStream(FILE_NAME))) {
            System.out.printf("%-20s %-20s %-10s %-8s %-5s %-5s\n", "Name", "Company", "Exp Date", "Price", "MG", "Qty");
            System.out.println("----------------------------------------------------------------------");
           // boolean found = false;
            while (true) {
                Medicine medicine = (Medicine) ois.readObject();
                if ((choice == 1 && medicine.name.equalsIgnoreCase(searchTerm)) ||
                    (choice == 2 && medicine.company.equalsIgnoreCase(searchTerm))) {
                    System.out.println(medicine);
                    found = true;
                }
            }
        } catch (EOFException e) {
            if (found==false) {
                System.out.println("No matching medicine found.");
            }
        } catch (IOException | ClassNotFoundException e) {
            System.err.println("Error searching medicines: " + e.getMessage());
        }
    }

    public static void deleteMedicine(Scanner scanner) {
        System.out.print("Enter the name of the medicine to delete: ");
        String medName = scanner.nextLine();

        File tempFile = new File("temp.dat");
        boolean found = false;

        try (ObjectInputStream ois = new ObjectInputStream(new FileInputStream(FILE_NAME));
             ObjectOutputStream oos = new ObjectOutputStream(new FileOutputStream(tempFile))) {

            while (true) {
                Medicine medicine = (Medicine) ois.readObject();
                if (!medicine.name.equalsIgnoreCase(medName)) {
                    oos.writeObject(medicine);
                } else {
                    found = true;
                }
            }
        } catch (EOFException e) {
            // End of file reached
        } catch (IOException | ClassNotFoundException e) {
            System.err.println("Error deleting medicine: " + e.getMessage());
        }

        if (found) {
            if (!tempFile.renameTo(new File(FILE_NAME))) {
                System.err.println("Error renaming temporary file.");
            } else {
                System.out.println("Medicine deleted successfully!");
            }
        } else {
            tempFile.delete();
            System.out.println("Medicine not found.");
        }
    }
}
