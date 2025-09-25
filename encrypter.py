class CustomEncrypter:
    def __init__(self):
        self.encryption_map = {
            
            'A': '%g7!r$XQ#d9*Fv2@Pq8z^K0&bR!mLw3~sH',
            'B': '!P^#v2@Z9*wx$Tq7&KeR%f3G0~yLmD8rS',
            'C': '^Qw9$z*2&F#8@P!b7%Rm0tL~YkD3pXsV',
            'D': '*9@R%t#K2q$z7&Fv3!0^Lm8YpD~sGxHw',
            'E': '$v2@P!q9#r^8*Z&3Rm0%tL7~kDgXsHwF',
            'F': '#z*Q9@2$R^8!p7&v3%tL0~GmDkXsFwY',
            'G': '&R9!p^2#z$8@q7*3%Fv0~tLmDkXsHwG',
            'H': '9!@#^$%&*()_+Qw8z2P7r3t0LmFkDsY',
            'I': '!Q9z$2@#^8*P7&v3%0rLmGkD~tXsFwR',
            'J': '^*z9@2$Q#8!P7&v3%0rLmFktD~xGsYw',
            'K': '*P9^@#2$z8!7&v3%0rLmFktD~xGqYsR',
            'L': '$Q9z*2@#^8!P7&v3%0rLmFkDt~xGqYs',
            'M': '#P9^2@z$8!*7&v3%0rLmFkDt~xGqYsR',
            'N': '%z9@Q2$#8!^*P7&v3%0rLmFkDt~xGqRs',
            'O': '@9#z$2Q^8!*P7&v3%0rLmFkDt~xGqRs%',
            'P': '9#@$^2z*8!P7&v3%0rLmFkDt~xGqRsQ',
            'Q': '*9@Q$2#z8!^P7&v3%0rLmFkDt~xGqRs%',
            'R': '!9@#^$2z*8P7&v3%0rLmFkDt~xGqRsQ%',
            'S': '^9$#z*2@Q8!P7&v3%0rLmFkDt~xGqRs%',
            'T': '$9@#^2z*8Q!P7&v3%0rLmFkDt~xGqRs%',
            'U': '#9$@^2z*8Q!P7&v3%0rLmFkDt~xGqRs%',
            'V': '%9#@^2z*8Q!P7&v3%0rLmFkDt~xGqRs!',
            'W': '&9#@^2z*8Q!P7&v3%0rLmFkDt~xGqRs#',
            'X': '09#@^2z*8Q!P7&v3%0rLmFkDt~xGqRs^',
            'Y': '!0#@^29z*8Q!P7&v3%0rLmFkDt~xGqRs$',
            'Z': '^0#@!29z*8Q!P7&v3%0rLmFkDt~xGqRs%',
            
            
            'a': 's#7t$G!vPqR9^x&L2@kz%N0*Bf4)w~Y|m8{D}Q6:U;H<)J',
            'b': '^dG9@z%L2!p#0X&f8*W)q~M7{T}E:K;V|r4$Y6N<)h5U',
            'c': '4vT#^q9@L%z2!x&F*0)R~m7{S}D:K;G|p6$Y1N<)H5U8',
            'd': '%R8!g^2@z#L9&x*0)F~m4{T}S}E:K;V|q7$Y6N<)h5U3',
            'e': 'q!3^R#z9@L%2&f*0)X~m7{T}S}D:K;G|p6$Y1N<)H5U8',
            'f': '*P7^q9@z$2#L8!&x0)F~m4{T}S}D:K;G|p6$Y1N<)H5U',
            'g': '8#Q^r2@z!9%L4&x*0)F~m7{T}S}D:K;G|p6$Y1N<)H5U',
            'h': '!H9@#^2z$8&L*0)q7%F~m4{T}S}D:K;G|p6$Y1N<)x5U',
            'i': '^!q9@2$#z8L*P7&x0)F~m4{T}S}D:K;G|p6$Y1N<)H5U',
            'j': '*9@Q$2#z8L!^P7&x0)F~m4{T}S}D:K;G|p6$Y1N<)H5U',
            'k': '3G!^z9@2$#L8*P7&x0)F~m4{T}S}D:K;V|p6$Y1N<)H5U',
            'l': '5z^9!@#2$L*8P7&x0)F~m4{T}S}D:K;G|p6$Y1N<)H3U',
            'm': '#P9^2@z$8!*7&v3%0rLmFkDt~xGqRs!4Y1N<)H5U',
            'n': '%z9@Q2$#8!^*P7&v3%0rLmFkDt~xGqRs!H5U4Y1N<',
            'o': '@9#z$2Q^8!*P7&v3%0rLmFkDt~xGqRs%H5U4Y1N<',
            'p': '9#@$^2z*8!P7&v3%0rLmFkDt~xGqRsQ!H5U4Y1N<',
            'q': '*9@Q$2#z8!^P7&v3%0rLmFkDt~xGqRs%H5U4Y1N<',
            'r': '!9@#^$2z*8P7&v3%0rLmFkDt~xGqRsQ%H5U4Y1N<',
            's': '^9$#z*2@Q8!P7&v3%0rLmFkDt~xGqRs%H5U4Y1N<',
            't': '$9@#^2z*8Q!P7&v3%0rLmFkDt~xGqRs%H5U4Y1N<',
            'u': '#9$@^2z*8Q!P7&v3%0rLmFkDt~xGqRs%H5U4Y1N<',
            'v': '%9#@^2z*8Q!P7&v3%0rLmFkDt~xGqRs!H5U4Y1N<',
            'w': '&9#@^2z*8Q!P7&v3%0rLmFkDt~xGqRs#H5U4Y1N<',
            'x': '09#@^2z*8Q!P7&v3%0rLmFkDt~xGqRs^H5U4Y1N<',
            'y': '!0#@^29z*8Q!P7&v3%0rLmFkDt~xGqRs$H5U4Y1N<',
            'z': '^0#@!29z*8Q!P7&v3%0rLmFkDt~xGqRs%H5U4Y1N<',
            
            
            '0': '3QRpn%2!@0:~KH|q(\'O975di:q3FiV$lqV7"l4;&b?\\?Dx7D',
            '1': '*E:a#GSYBE#)pMYT)/B[j_y4`z.1<X;+mOe0`s)n&yO:8>M%',
            '2': '@IOgLf>:^W<rzW`l=Q%`pd7):4g.64`Cj8||];q(uSR>Ovw/',
            '3': 'jH#AklRHxHOo+:$H~}Xdl3d3cM/G]vd\\0R.g1x[X#bO|`]bU',
            '4': '\')q~^,!fLt}|a{.{y}ItzB7Z;Eg+m9n7byz-8yrWQN#~^J"7',
            '5': 'A<\'TNH-(zC+bd-nsN-M#:mT>Uj(L,f9s?y=a,V3B1rpLuVFA',
            '6': '@A5,{uGh-kQo6/(le}u#4o\'hA[Vq9?{:+-BLf&6I-6qvGO#_',
            '7': '."E[@zE3fyt3]QB*[w9@iJJ\\5}]^CuZJ]Y*ZYk0VNc4IquX)',
            '8': '+h8>^L.]aq-~o:rcaVe@>X6onEv`)R9)<N!K]K!,/")HEL[:',
            '9': 'i0Bh:dT5c!{/~wmaz$R\\GG)S!MIA~a:zE+Am%zyw%[(x`}ep',
            
            
            '+': 'BU`!uNk4w|=_%$Y37o:*4}ihp~oTym;-@)$%,o9YwQ@tJdwe',
            '-': 'v3J!q@Z#9^2x$Lm8*P0)F~t4{S}D:K;G|p6$Y1N<)H5U',
            '*': '*T9@#L2^q$8!x&0)F~m7{S}D}E:K;G|p6$Y1N<)H5U4v',
            '/': '/Q9@#^2z$8!L*P7&x0)F~m4{T}S}D:K;G|p6$Y1N<)H5',
            '=': '=k9@#^2z$8!L*P7&x0)F~m4{T}S}D:K;G|p6$Y1N<',
            '%': '%q9@#^2z$8!L*P7&x0)F~m4{T}S}D:K;G|p6$Y1N<',
            '^': '^r9@#^2z$8!L*P7&x0)F~m4{T}S}D:K;G|p6$Y1N<',
            '&': '&t9@#^2z$8!L*P7&x0)F~m4{T}S}D:K;G|p6$Y1N<',
            '(': '(u9@#^2z$8!L*P7&x0)F~m4{T}S}D:K;G|p6$Y1N<',
            ')': ')i9@#^2z$8!L*P7&x0)F~m4{T}S}D:K;G|p6$Y1N<',
            '[': '[o9@#^2z$8!L*P7&x0)F~m4{T}S}D:K;G|p6$Y1N<',
            ']': ']p9@#^2z$8!L*P7&x0)F~m4{T}S}D:K;G|p6$Y1N<',
            '{': '{a9@#^2z$8!L*P7&x0)F~m4{T}S}D:K;G|p6$Y1N<',
            '}': '}s9@#^2z$8!L*P7&x0)F~m4{T}S}D:K;G|p6$Y1N<',
            '<': '<d9@#^2z$8!L*P7&x0)F~m4{T}S}D:K;G|p6$Y1N<',
            '>': '>f9@#^2z$8!L*P7&x0)F~m4{T}S}D:K;G|p6$Y1N<',
            '.': '.g9@#^2z$8!L*P7&x0)F~m4{T}S}D:K;G|p6$Y1N<',
            ',': ',h9@#^2z$8!L*P7&x0)F~m4{T}S}D:K;G|p6$Y1N<',
            ';': ';j9@#^2z$8!L*P7&x0)F~m4{T}S}D:K;G|p6$Y1N<',
            ':': ':k9@#^2z$8!L*P7&x0)F~m4{T}S}D:K;G|p6$Y1N<',
            '?': '?l9@#^2z$8!L*P7&x0)F~m4{T}S}D:K;G|p6$Y1N<',
            '!': '!m9@#^2z$8!L*P7&x0)F~m4{T}S}D:K;G|p6$Y1N<',
            '@': '@n9@#^2z$8!L*P7&x0)F~m4{T}S}D:K;G|p6$Y1N<',
            '#': '#o9@#^2z$8!L*P7&x0)F~m4{T}S}D:K;G|p6$Y1N<',
            '\\': '\\p9@#^2z$8!L*P7&x0)F~m4{T}S}D:K;G|p6$Y1N<',
            '|': '|q9@#^2z$8!L*P7&x0)F~m4{T}S}D:K;G|p6$Y1N<',
            '~': '~r9@#^2z$8!L*P7&x0)F~m4{T}S}D:K;G|p6$Y1N<',
            '`': '`s9@#^2z$8!L*P7&x0)F~m4{T}S}D:K;G|p6$Y1N<',
            '\'': '\'t9@#^2z$8!L*P7&x0)F~m4{T}S}D:K;G|p6$Y1N<',
            '"': '"u9@#^2z$8!L*P7&x0)F~m4{T}S}D:K;G|p6$Y1N<',
            ' ': '_v9@#^2z$8!L*P7&x0)F~m4{T}S}D:K;G|p6$Y1N<'
        }
        
       
        self.decryption_map = {v: k for k, v in self.encryption_map.items()}
    
    def encrypt(self, text):
        """Encrypt the input text using the custom mapping"""
        encrypted_text = ""
        for char in text:
            if char in self.encryption_map:
                encrypted_text += self.encryption_map[char]
            else:
                
                encrypted_text += char
        return encrypted_text
    
    def decrypt(self, encrypted_text):
        """Decrypt the input text using the reverse mapping"""
        decrypted_text = ""
        i = 0
        
        
        while i < len(encrypted_text):
            found_match = False
            
            
            for length in range(len(encrypted_text) - i, 0, -1):
                substring = encrypted_text[i:i + length]
                if substring in self.decryption_map:
                    decrypted_text += self.decryption_map[substring]
                    i += length
                    found_match = True
                    break
            
            if not found_match:
                
                decrypted_text += encrypted_text[i]
                i += 1
        
        return decrypted_text



def main():
    encrypter = CustomEncrypter()
    

    original_text = "Hello World 123!"
    print(f"Original text: {original_text}")
    

    encrypted = encrypter.encrypt(original_text)
    print(f"Encrypted text: {encrypted}")
    

    decrypted = encrypter.decrypt(encrypted)
    print(f"Decrypted text: {decrypted}")
    if original_text == decrypted:
        print("✅ Encryption and decryption successful!")
    else:
        print("❌ Error in encryption/decryption process")
    
    print("\n" + "="*50)
    print("INTERACTIVE MODE")
    print("="*50)
    
    while True:
        print("\nChoose an option:")
        print("1. Encrypt text")
        print("2. Decrypt text")
        print("3. Exit")
        
        choice = input("Enter your choice (1-3): ").strip()
        
        if choice == '1':
            text = input("Enter text to encrypt: ")
            encrypted = encrypter.encrypt(text)
            print(f"Encrypted: {encrypted}")
            
        elif choice == '2':
            text = input("Enter text to decrypt: ")
            decrypted = encrypter.decrypt(text)
            print(f"Decrypted: {decrypted}")
            
        elif choice == '3':
            print("Goodbye!")
            break
            
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()