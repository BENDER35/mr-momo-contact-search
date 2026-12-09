using System;
using System.Text;
using System.Text.RegularExpressions;
using System.Net.Http;
using System.Threading.Tasks;

namespace MrMomoSearch
{
    class Program
    {
        static async Task Main(string[] args)
        {
            Console.WriteLine(new string('=', 60));
            Console.WriteLine("   Mr. Momo Contact Search Tool - .NET Version");
            Console.WriteLine(new string('=', 60));
            Console.WriteLine();

            // Parse arguments
            string domain = "mr-momo.com";
            string reference = null;
            string email = null;

            for (int i = 0; i < args.Length; i++)
            {
                if (args[i] == "-d" || args[i] == "--domain")
                {
                    domain = args[++i];
                }
                else if (args[i] == "-r" || args[i] == "--reference")
                {
                    reference = args[++i];
                }
                else if (args[i] == "-e" || args[i] == "--email")
                {
                    email = args[++i];
                }
            }

            Console.WriteLine($"[*] Domain: {domain}");
            Console.WriteLine($"[*] Reference: {reference ?? "N/A"}");
            Console.WriteLine($"[*] Email: {email ?? "N/A"}");
            Console.WriteLine(new string('-', 60));

            // Search emails and phones
            var (emails, phones) = SearchContacts(domain, reference, email);

            Console.WriteLine();
            Console.WriteLine("[*] Summary:");
            if (emails.Count > 0)
            {
                Console.WriteLine($"[+] Email addresses found: {string.Join(", ", emails.Distinct())}");
            }
            else
            {
                Console.WriteLine("[!] No email addresses found");
            }

            if (phones.Count > 0)
            {
                Console.WriteLine($"[+] Phone numbers found: {string.Join(", ", phones.Distinct())}");
            }
            else
            {
                Console.WriteLine("[!] No phone numbers found");
            }

            Console.WriteLine(new string('-', 60));

            // Save results
            string timestamp = DateTime.Now.ToString("yyyyMMdd_HHmmss");
            string filename = $"mr_momo_results_{timestamp}.json";

            var results = new
            {
                timestamp,
                domain,
                reference,
                email,
                emailAddresses = emails.Distinct().ToList(),
                phoneNumbers = phones.Distinct().ToList(),
                source = ".NET Contact Search Tool"
            };

            try
            {
                string json = System.Text.Json.JsonSerializer.Serialize(results, new System.Text.Json.JsonSerializerOptions { WriteIndented = true });
                await File.WriteAllTextAsync(filename, json);
                Console.WriteLine($"[+] Results saved to: {filename}");
            }
            catch (Exception ex)
            {
                Console.WriteLine($"[!] Error saving results: {ex.Message}");
            }
        }

        static (List<string> emails, List<string> phones) SearchContacts(string domain, string reference, string email)
        {
            var emails = new List<string>();
            var phones = new List<string>();

            try
            {
                // Use theHarvester or similar via process
                var psi = new System.Diagnostics.ProcessStartInfo
                {
                    FileName = "theharvester",
                    Arguments = $"-d {domain} -l 50",
                    RedirectStandardOutput = true,
                    RedirectStandardError = true,
                    UseShellExecute = false,
                    CreateNoWindow = true
                };

                using var process = System.Diagnostics.Process.Start(psi);
                if (process != null)
                {
                    process.WaitForExit(60000);
                    string output = process.StandardOutput.ReadToEnd();

                    // Extract emails
                    var foundEmails = Regex.Matches(output, @"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}");
                    foreach (Match match in foundEmails)
                    {
                        emails.Add(match.Value);
                    }

                    // Extract phones (Spanish format)
                    var foundPhones = Regex.Matches(output, @"(?:\+?34|0034|34)?[6y9][0-9]{8}");
                    foreach (Match match in foundPhones)
                    {
                        phones.Add(match.Value);
                    }
                }
            }
            catch (Exception ex)
            {
                Console.WriteLine($"[!] Search error: {ex.Message}");
            }

            return (emails, phones);
        }
    }
}