Data SEGMENT
    A DB 15           
    B DW 150h         
    C DB 5            
    D DB 4            
    X DW ?            
    Temp DW ?         
Data ENDS

Outstack SEGMENT Stack
    DB 100h DUP (?)
Outstack ENDS

ASSUME CS:Code, DS:Data, SS:Outstack

Code SEGMENT
Start:
    mov AX, Data
    mov DS, AX

    mov AL, C           
    cbw                 
    sub AX, B           
    
    mov Temp, AX        
    
    mov AL, A           
    mul AL              
    
    mov BL, D           
    mov BH, 0           
    add AX, BX          
    
    mov BX, Temp        
    
    cwd                 
    
    idiv BX             
    
    mov X, AX           
    
    mov AX, 4C00h
    int 21h
    
Code ENDS
END Start