// PlayerInputHandler.cpp
// A C++ class for handling player input in Unreal Engine

#include "CoreMinimal.h"
#include "GameFramework/PlayerController.h"
#include "GameFramework/Pawn.h"
#include "Components/InputComponent.h"

// Player input handler class
class PlayerInputHandler : public APlayerController
{
public:
    // Constructor
    PlayerInputHandler();

    // Called when the game starts or when spawned
    virtual void BeginPlay() override;

    // Called every frame
    virtual void Tick(float DeltaTime) override;

    // Called to bind functionality to input
    virtual void SetupInputComponent() override;

protected:
    // Input binding functions
    void MoveForward(float Value);
    void MoveRight(float Value);
    void Turn(float Rate);
    void LookUp(float Rate);
    void Jump();
    void StopJumping();
    void Crouch();
    void UnCrouch();

private:
    // Movement variables
    bool bIsCrouched;
};

// Constructor implementation
PlayerInputHandler::PlayerInputHandler()
{
    // Set this controller to call Tick() every frame
    PrimaryActorTick.bCanEverTick = true;
    
    // Initialize variables
    bIsCrouched = false;
}

// BeginPlay implementation
void PlayerInputHandler::BeginPlay()
{
    Super::BeginPlay();
}

// Tick implementation
void PlayerInputHandler::Tick(float DeltaTime)
{
    Super::Tick(DeltaTime);
}

// SetupInputComponent implementation
void PlayerInputHandler::SetupInputComponent()
{
    Super::SetupInputComponent();

    // Bind input actions
    InputComponent->BindAxis("MoveForward", this, &PlayerInputHandler::MoveForward);
    InputComponent->BindAxis("MoveRight", this, &PlayerInputHandler::MoveRight);
    InputComponent->BindAxis("Turn", this, &PlayerInputHandler::Turn);
    InputComponent->BindAxis("LookUp", this, &PlayerInputHandler::LookUp);
    
    InputComponent->BindAction("Jump", IE_Pressed, this, &PlayerInputHandler::Jump);
    InputComponent->BindAction("Jump", IE_Released, this, &PlayerInputHandler::StopJumping);
    InputComponent->BindAction("Crouch", IE_Pressed, this, &PlayerInputHandler::Crouch);
    InputComponent->BindAction("Crouch", IE_Released, this, &PlayerInputHandler::UnCrouch);
}

// Movement function implementations
void PlayerInputHandler::MoveForward(float Value)
{
    if ((GetPawn() != nullptr) && (Value != 0.0f))
    {
        // Find forward direction
        const FRotator Rotation = GetControlRotation();
        const FRotator YawRotation(0, Rotation.Yaw, 0);

        // Get forward vector
        const FVector Direction = FRotationMatrix(YawRotation).GetUnitAxis(EAxis::X);
        GetPawn()->AddMovementInput(Direction, Value);
    }
}

void PlayerInputHandler::MoveRight(float Value)
{
    if ((GetPawn() != nullptr) && (Value != 0.0f))
    {
        // Find right direction
        const FRotator Rotation = GetControlRotation();
        const FRotator YawRotation(0, Rotation.Yaw, 0);

        // Get right vector
        const FVector Direction = FRotationMatrix(YawRotation).GetUnitAxis(EAxis::Y);
        GetPawn()->AddMovementInput(Direction, Value);
    }
}

void PlayerInputHandler::Turn(float Rate)
{
    // Calculate delta for this frame from the rate information
    AddYawInput(Rate * BaseTurnRate * GetWorld()->GetDeltaSeconds());
}

void PlayerInputHandler::LookUp(float Rate)
{
    // Calculate delta for this frame from the rate information
    AddPitchInput(Rate * BaseLookUpRate * GetWorld()->GetDeltaSeconds());
}

void PlayerInputHandler::Jump()
{
    if (GetPawn() != nullptr)
    {
        GetPawn()->Jump();
    }
}

void PlayerInputHandler::StopJumping()
{
    if (GetPawn() != nullptr)
    {
        GetPawn()->StopJumping();
    }
}

void PlayerInputHandler::Crouch()
{
    if (GetPawn() != nullptr && !bIsCrouched)
    {
        GetPawn()->Crouch();
        bIsCrouched = true;
    }
}

void PlayerInputHandler::UnCrouch()
{
    if (GetPawn() != nullptr && bIsCrouched)
    {
        GetPawn()->UnCrouch();
        bIsCrouched = false;
    }
}