// PlayerInputHandler_FhDxUarv.cpp
// A class to handle player input in Unreal Engine

#include "CoreMinimal.h"
#include "GameFramework/PlayerController.h"
#include "GameFramework/Character.h"
#include "GameFramework/CharacterMovementComponent.h"
#include "Components/InputComponent.h"

// Player input handler class
class PlayerInputHandler : public APlayerController
{
public:
    // Constructor
    PlayerInputHandler();

    // Called to bind functionality to input
    virtual void SetupInputComponent() override;

protected:
    // Input functions
    void MoveForward(float Value);
    void MoveRight(float Value);
    void Turn(float Rate);
    void LookUp(float Rate);
    void Jump();
    void StopJumping();
    
private:
    // Reference to the controlled character
    ACharacter* ControlledCharacter;
};

// Constructor implementation
PlayerInputHandler::PlayerInputHandler()
{
    // Set this controller to call Tick() every frame
    PrimaryActorTick.bCanEverTick = true;
}

// Setup input bindings
void PlayerInputHandler::SetupInputComponent()
{
    Super::SetupInputComponent();

    // Ensure we have a valid input component
    if (InputComponent)
    {
        // Movement bindings
        InputComponent->BindAxis("MoveForward", this, &PlayerInputHandler::MoveForward);
        InputComponent->BindAxis("MoveRight", this, &PlayerInputHandler::MoveRight);
        InputComponent->BindAxis("Turn", this, &PlayerInputHandler::Turn);
        InputComponent->BindAxis("LookUp", this, &PlayerInputHandler::LookUp);

        // Action bindings
        InputComponent->BindAction("Jump", IE_Pressed, this, &PlayerInputHandler::Jump);
        InputComponent->BindAction("Jump", IE_Released, this, &PlayerInputHandler::StopJumping);
    }
}

// Move forward/backward
void PlayerInputHandler::MoveForward(float Value)
{
    if (ControlledCharacter && Value != 0.0f)
    {
        // Find forward direction
        const FRotator Rotation = ControlledCharacter->GetControlRotation();
        const FRotator YawRotation(0, Rotation.Yaw, 0);

        // Get forward vector
        const FVector Direction = FRotationMatrix(YawRotation).GetUnitAxis(EAxis::X);
        ControlledCharacter->AddMovementInput(Direction, Value);
    }
}

// Move right/left
void PlayerInputHandler::MoveRight(float Value)
{
    if (ControlledCharacter && Value != 0.0f)
    {
        // Find right direction
        const FRotator Rotation = ControlledCharacter->GetControlRotation();
        const FRotator YawRotation(0, Rotation.Yaw, 0);

        // Get right vector
        const FVector Direction = FRotationMatrix(YawRotation).GetUnitAxis(EAxis::Y);
        ControlledCharacter->AddMovementInput(Direction, Value);
    }
}

// Turn (mouse X-axis)
void PlayerInputHandler::Turn(float Rate)
{
    if (ControlledCharacter && Rate != 0.0f)
    {
        ControlledCharacter->AddControllerYawInput(Rate * BaseTurnRate * GetWorld()->GetDeltaSeconds());
    }
}

// Look up/down (mouse Y-axis)
void PlayerInputHandler::LookUp(float Rate)
{
    if (ControlledCharacter && Rate != 0.0f)
    {
        ControlledCharacter->AddControllerPitchInput(Rate * BaseLookUpRate * GetWorld()->GetDeltaSeconds());
    }
}

// Jump action
void PlayerInputHandler::Jump()
{
    if (ControlledCharacter)
    {
        ControlledCharacter->Jump();
    }
}

// Stop jumping
void PlayerInputHandler::StopJumping()
{
    if (ControlledCharacter)
    {
        ControlledCharacter->StopJumping();
    }
}