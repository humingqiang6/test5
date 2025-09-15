section .text
    global _start

; Function to add two numbers
; Parameters: 
;   eax - first number
;   ebx - second number
; Returns:
;   eax - sum of the two numbers
add_numbers:
    add eax, ebx    ; Add ebx to eax, result in eax
    ret             ; Return to caller

_start:
    ; Example usage:
    ; Add 5 and 3
    mov eax, 5      ; First number
    mov ebx, 3      ; Second number
    call add_numbers ; Call our function
    
    ; Exit the program
    mov ebx, 0      ; Exit code
    mov eax, 1      ; sys_exit
    int 0x80        ; Call kernel