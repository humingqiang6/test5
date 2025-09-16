// PlayerInputPawn.h
// Header file for the Player Input Pawn class

#pragma once

#include "CoreMinimal.h"
#include "GameFramework/Pawn.h"
#include "PlayerInputPawn.generated.h"

UCLASS()
class APlayerInputPawn : public APawn
{
    GENERATED_BODY()

public:
    // Constructor
    APlayerInputPawn();
    
    // Setup input bindings
    virtual void SetupPlayerInputComponent(UInputComponent* PlayerInputComponent) override;
    
    // Movement input functions
    UFUNCTION()
    void MoveForward(float Value);
    
    UFUNCTION()
    void MoveRight(float Value);
    
    // Action input functions
    UFUNCTION()
    void Jump();
    
    UFUNCTION()
    void Crouch();
    
    UFUNCTION()
    void Interact();
    
    // Rotation input functions
    UFUNCTION()
    void Turn(float Rate);
    
    UFUNCTION()
    void LookUp(float Rate);
    
private:
    // Movement speeds
    UPROPERTY(EditAnywhere, Category = "Movement")
    float MoveSpeed;
    
    UPROPERTY(EditAnywhere, Category = "Movement")
    float TurnSpeed;
};