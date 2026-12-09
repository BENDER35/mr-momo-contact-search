package org.mrmomo.search;

import java.io.*;
import java.util.*;
import java.util.regex.*;
import java.time.LocalDateTime;
import java.time.format.DateTimeFormatter;

public class MrMomoSearch {

    private static final String DEFAULT_DOMAIN = "mr-momo.com";
    private static final Pattern EMAIL_PATTERN = Pattern.compile("[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\\.[a-zA-Z]{2,}");
    private static final Pattern PHONE_PATTERN = Pattern.compile("(?:\\+?34|0034|34)?[6y9][0-9]{8}");

    public static void main(String[] args) {
        System.out.println("=".repeat(60));
        System.out.println("   Mr. Momo Contact Search Tool - Java Version");
        System.out.println("=".repeat(60));
        System.out.println();

        // Parse arguments
        String domain = DEFAULT_DOMAIN;
        String reference = null;
        String email = null;

        for (int i = 0; i < args.length; i++) {
            switch (args[i]) {
                case "-d":
                case "--domain":
                    domain = args[++i];
                    break;
                case "-r":
                case "--reference":
                    reference = args[++i];
                    break;
                case "-e":
                case "--email":
                    email = args[++i];
                    break;
            }
        }

        System.out.printf("[*] Domain: %s%n", domain);
        System.out.printf("[*] Reference: %s%n", reference != null ? reference : "N/A");
        System.out.printf("[*] Email: %s%n", email != null ? email : "N/A");
        System.out.println("-".repeat(60));

        // Search contacts
        List<String> emails = new ArrayList<>();
        List<String> phones = new ArrayList<>();

        try {
            // Run theHarvester
            ProcessBuilder pb = new ProcessBuilder(
                "theharvester", "-d", domain, "-l", "50"
            );
            pb.redirectErrorStream(true);
            Process process = pb.start();
            try (BufferedReader reader = new BufferedReader(new InputStreamReader(process.getInputStream()))) {
                StringBuilder output = new StringBuilder();
                String line;
                while ((line = reader.readLine()) != null) {
                    output.append(line).append("\n");
                }
                process.waitFor();

                String outputStr = output.toString();

                // Extract emails
                Matcher emailMatcher = EMAIL_PATTERN.matcher(outputStr);
                while (emailMatcher.find()) {
                    emails.add(emailMatcher.group());
                }

                // Extract phones
                Matcher phoneMatcher = PHONE_PATTERN.matcher(outputStr);
                while (phoneMatcher.find()) {
                    phones.add(phoneMatcher.group());
                }
            }
        } catch (Exception e) {
            System.out.printf("[!] Search error: %s%n", e.getMessage());
        }

        // Display results
        System.out.println();
        System.out.println("[*] Summary:");
        if (!emails.isEmpty()) {
            System.out.printf("[+] Email addresses found: %s%n",
                String.join(", ", new HashSet<>(emails)));
        } else {
            System.out.println("[!] No email addresses found");
        }

        if (!phones.isEmpty()) {
            System.out.printf("[+] Phone numbers found: %s%n",
                String.join(", ", new HashSet<>(phones)));
        } else {
            System.out.println("[!] No phone numbers found");
        }

        System.out.println("-".repeat(60));

        // Save results
        String timestamp = LocalDateTime.now().format(DateTimeFormatter.ofPattern("yyyyMMdd_HHmmss"));

        String filename = "mr_momo_results_" + timestamp + ".json";

        // Manual JSON serialization
        try (PrintWriter writer = new PrintWriter(new FileWriter(filename))) {
            writer.println("{");
            writer.println("  \"timestamp\": \"" + timestamp + "\",");
            writer.println("  \"domain\": \"" + domain + "\",");
            writer.println("  \"reference\": \"" + (reference != null ? reference : "N/A") + "\",");
            writer.println("  \"email\": \"" + (email != null ? email : "N/A") + "\",");
            
            // Write emailAddresses array
            writer.print("  \"emailAddresses\": [");
            for (int i = 0; i < emails.size(); i++) {
                if (i > 0) writer.print(", ");
                writer.print("\"" + emails.get(i).replace("\\", "\\\\").replace("\"", "\\\"") + "\"");
            }
            writer.println("],");
            
            // Write phoneNumbers array
            writer.print("  \"phoneNumbers\": [");
            for (int i = 0; i < phones.size(); i++) {
                if (i > 0) writer.print(", ");
                writer.print("\"" + phones.get(i).replace("\\", "\\\\").replace("\"", "\\\\\"") + "\"");
            }
            writer.println("],");
            
            writer.println("  \"source\": \"Java Contact Search Tool\"");
            writer.println("}");
            System.out.printf("[+] Results saved to: %s%n", filename);
        } catch (IOException e) {
            System.out.printf("[!] Error saving results: %s%n", e.getMessage());
        }
    }
}