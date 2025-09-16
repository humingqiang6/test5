// PlayerInputPawn.cpp
// A Pawn class that handles player input in Unreal Engine

#include "CoreMinimal.h"
#include "GameFramework/Pawn.h"
#include "GameFramework/PlayerController.h"
#include "Components/InputComponent.h"
#include "GameFramework/Controller.h"
#include "PlayerInputPawn.h"

// Constructor implementation
APlayerInputPawn::APlayerInputPawn()
{
    MoveSpeed = 100.0f;
    TurnSpeed = 50.0f;
    
    // Set this pawn to call Tick() every frame
    PrimaryActorTick.bCanEverTick = true;
}

// Setup input bindings
void APlayerInputPawn::SetupPlayerInputComponent(UInputComponent* PlayerInputComponent)
{
    Super::SetupPlayerInputComponent(PlayerInputComponent);
    
    if (PlayerInputComponent)
    {
        // Movement bindings
        PlayerInputComponent->BindAxis("MoveForward", this, &APlayerInputPawn::MoveForward);
        PlayerInputComponent->BindAxis("MoveRight", this, &APlayerInputPawn::MoveRight);
        
        // Rotation bindings
        PlayerInputComponent->BindAxis("Turn", this, &APlayerInputPawn::Turn);
        PlayerInputComponent->BindAxis("LookUp", this, &APlayerInputPawn::LookUp);
        
        // Action bindings
        PlayerInputComponent->BindAction("Jump", IE_Pressed, this, &APlayerInputPawn::Jump);
        PlayerInputComponent->BindAction("Crouch", IE_Pressed, this, &APlayerInputPawn::Crouch);
        PlayerInputComponent->BindAction("Interact", IE_Pressed, this, &APlayerInputPawn::Interact);
    }
}

// Movement input implementations
void APlayerInputPawn::MoveForward(float Value)
{
    if (Value != 0.0f)
    {
        // Get forward direction
        FVector Direction = GetActorForwardVector();
        AddMovementInput(Direction, Value);
    }
}

void APlayerInputPawn::MoveRight(float Value)
{
    if (Value != 0.0f)
    {
        // Get right direction
        FVector Direction = GetActorRightVector();
        AddMovementInput(Direction, Value);
    }
}

// Action input implementations
void APlayerInputPawn::Jump()
{
    // Jump implementation
    ACharacter* Character = Cast<ACharacter>(GetController()->GetPawn());
    if (Character)
    {
        Character->Jump();
    }
}

void APlayerInputPawn::Crouch()
{
    // Crouch implementation
    ACharacter* Character = Cast<ACharacter>(GetController()->GetPawn());
    if (Character)
    {
        Character->Crouch();
    }
}

void APlayerInputPawn::Interact()
{
    // Implement interaction logic here
    // This could involve raycasting to find objects in front of the player
}

// Rotation input implementations
void APlayerInputPawn::Turn(float Rate)
{
    if (Rate != 0.0f)
    {
        AddControllerYawInput(Rate * TurnSpeed * GetWorld()->GetDeltaSeconds());
    }
}

void APlayerInputPawn::LookUp(float Rate)
{
    if (Rate != 0.0f)
    {
        AddControllerPitchInput(Rate * TurnSpeed * GetWorld()->GetDeltaSeconds());
    }
}