section .data
    msg db 'Hello', 0xA
    len equ $ - msg

section .text
    global _start

_start:
    ; write system call
    mov rax, 1        ; sys_write
    mov rdi, 1        ; stdout
    mov rsi, msg      ; message
    mov rdx, len      ; message length
    syscall

    ; exit system call
    mov rax, 60       ; sys_exit
    mov rdi, 0        ; status
    syscall