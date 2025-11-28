import random
import subprocess
import sys

if __name__ == "__main__": 
    grep_number = sys.argv[1]
    digits_amount = sys.argv[2] if len(sys.argv) >= 3 else 400000
    min_int = sys.argv[3] if len(sys.argv) >= 4 else 2443981384
    max_int = sys.argv[4] if len(sys.argv) >= 5 else 9999999384

    print(f"Generating {digits_amount} digits per irrational")
    print(f"Probing for {grep_number}\n")
    count = 1

    while True:
        try:
            number = random.randint(min_int, max_int)
            message = f'#{count} Generated for {number}: '
            count += 1

            subprocess.check_output(["make", "run", f"ARGS=\"{number} {digits_amount}\""])
            output = subprocess.check_output(["grep", f"{grep_number}", "output.txt"])

            print(message + 'success')

            break
        except KeyboardInterrupt:
            print('Exited')

            break
        except:
            print(message + 'fail')


        