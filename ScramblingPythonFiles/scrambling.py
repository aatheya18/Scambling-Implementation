def apply_scrambling(binary_seq, method, extra_info):
    scrambled = []
    prev_level = 1 if extra_info.lower() == "positive" else -1 if extra_info.lower() == "negative" else 1
    count_nonzero = int(extra_info) if method == "HDB3" and extra_info.isdigit() else 0
    
    i = 0
    while i < len(binary_seq):
        if binary_seq[i] == '0':
            # Check for B8ZS substitution
            if method == "B8ZS" and i + 8 <= len(binary_seq) and binary_seq[i:i+8] == "00000000":
                # Apply B8ZS substitution: 000VB0VB
                scrambled.extend([0, 0, 0, prev_level, -prev_level, 0, -prev_level, prev_level])
                i += 8
            # Check for HDB3 substitution
            elif method == "HDB3" and i + 4 <= len(binary_seq) and binary_seq[i:i+4] == "0000":
                if count_nonzero % 2 == 1:  # Odd number of non-zero pulses
                    # Use 000V
                    scrambled.extend([0, 0, 0, prev_level])
                    count_nonzero += 1  # V counts as a pulse
                else:
                    # Use B00V
                    scrambled.extend([-prev_level, 0, 0, prev_level])
                    count_nonzero += 2  # B and V count as pulses
                i += 4
            else:
                scrambled.append(0)
                i += 1
        elif binary_seq[i] == '1':
            if method == "HDB3":
                # For HDB3, first pulse polarity depends on non-zero count parity
                if count_nonzero == 0:
                    # First pulse is positive if even count (starting from 0)
                    prev_level = 1 if (count_nonzero % 2) == 0 else -1
                else:
                    prev_level *= -1
            else:  # B8ZS or AMI
                prev_level *= -1
            
            scrambled.append(prev_level)
            count_nonzero += 1
            i += 1
        else:
            i += 1  # Skip invalid characters (though we validate in the GUI)

    print("Scrambled Output:", scrambled)
    return scrambled