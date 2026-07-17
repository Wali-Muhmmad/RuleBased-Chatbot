import time
import english
import roman_urdu

def get_sanitized_input() -> str:
    try:
        raw_feed = input("Say something: ")
        return raw_feed.lower().strip()
    except (KeyboardInterrupt, EOFError):
        return "exit"

def main() -> None:
    start_time = time.time()
    kill_signals = {"exit", "bye", "quit"}
    
    # --- SAFE MERGE WITH PREFIXES 
    all_responses = {}
    
    for key, value in english.responses.items():
        all_responses[f"en_{key}"] = value
        
    
    for key, value in roman_urdu.responses.items():
        all_responses[f"ur_{key}"] = value

    print("======================================================================")
    print("      AURAENGINE: COLLISION-FREE MULTI-LINGUAL SYSTEM INITIALIZED    ")
    print("======================================================================")
    print(f"Total {len(all_responses)} unique operational routes mapped successfully.\n")

    while True:
        time.sleep(0.01)
        clean_input = get_sanitized_input()
        
        if not clean_input:
            continue
            
        if clean_input in kill_signals:
            print("\n[AuraEngine]: Closing operational threads safely. Goodbye!")
            break

        if clean_input == "uptime":
            execution_delta = time.time() - start_time
            print(f"[AuraEngine Telemetry]: Active session uptime is {execution_delta:.2f} seconds.")
            continue

        # --- SMART SMART SEARCH WITH LANGUAGE PRIORITY ---

        reply = all_responses.get(f"en_{clean_input}")
        
        
        if not reply:
            reply = all_responses.get(f"ur_{clean_input}")
            
        
        if not reply:
            reply = "[AuraEngine]: Phrase context unrecognized in English or Roman Urdu."

        print(reply)

if __name__ == "__main__":
    main()