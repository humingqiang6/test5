// PlayerInputHandler_Blhh9Jpf.cpp
// Implementation of the player input handler class for Unreal Engine

#include "CoreMinimal.h"
#include "GameFramework/PlayerController.h"
#include "GameFramework/Character.h"
#include "GameFramework/CharacterMovementComponent.h"
#include "Components/InputComponent.h"
#include "EnhancedInputComponent.h"
#include "EnhancedInputSubsystems.h"
#include "InputAction.h"
#include "InputMappingContext.h"

// Assuming we have a custom character class
#include "MyCharacter.h"

// Player input handler class
class PlayerInputHandler : public APlayerController
{
    GENERATED_BODY()

public:
    // Constructor
    PlayerInputHandler();

    // Called when the game starts or when spawned
    virtual void BeginPlay() override;

    // Called to bind functionality to input
    virtual void SetupInputComponent() override;

protected:
    // Input actions
    UPROPERTY(EditAnywhere, BlueprintReadOnly, Category = "Input")
    class UInputAction* JumpAction;

    UPROPERTY(EditAnywhere, BlueprintReadOnly, Category = "Input")
    class UInputAction* MoveAction;

    UPROPERTY(EditAnywhere, BlueprintReadOnly, Category = "Input")
    class UInputAction* LookAction;

    // Input mapping context
    UPROPERTY(EditAnywhere, BlueprintReadOnly, Category = "Input")
    class UInputMappingContext* DefaultMappingContext;

    // Callback functions for input actions
    void OnJumpActionStarted(const FInputActionValue& Value);
    void OnJumpActionStopped(const FInputActionValue& Value);
    
    void OnMoveAction(const FInputActionValue& Value);
    void OnLookAction(const FInputActionValue& Value);

private:
    // Reference to the controlled character
    AMyCharacter* ControlledCharacter;
};

// Constructor implementation
PlayerInputHandler::PlayerInputHandler()
{
    // Set this controller to call Tick() every frame
    PrimaryActorTick.bCanEverTick = true;
}

// BeginPlay implementation
void PlayerInputHandler::BeginPlay()
{
    Super::BeginPlay();

    // Get the controlled character
    ControlledCharacter = Cast<AMyCharacter>(GetCharacter());

    // Add input mapping context
    if (UEnhancedInputLocalPlayerSubsystem* Subsystem = ULocalPlayer::GetSubsystem<UEnhancedInputLocalPlayerSubsystem>(GetLocalPlayer()))
    {
        Subsystem->AddMappingContext(DefaultMappingContext, 0);
    }
}

// SetupInputComponent implementation
void PlayerInputHandler::SetupInputComponent()
{
    Super::SetupInputComponent();

    // Cast to enhanced input component
    if (UEnhancedInputComponent* EnhancedInputComponent = CastChecked<UEnhancedInputComponent>(InputComponent))
    {
        // Bind jump actions
        EnhancedInputComponent->BindAction(JumpAction, ETriggerEvent::Started, this, &PlayerInputHandler::OnJumpActionStarted);
        EnhancedInputComponent->BindAction(JumpAction, ETriggerEvent::Completed, this, &PlayerInputHandler::OnJumpActionStopped);

        // Bind movement action
        EnhancedInputComponent->BindAction(MoveAction, ETriggerEvent::Triggered, this, &PlayerInputHandler::OnMoveAction);

        // Bind look action
        EnhancedInputComponent->BindAction(LookAction, ETriggerEvent::Triggered, this, &PlayerInputHandler::OnLookAction);
    }
}

// Jump action started callback
void PlayerInputHandler::OnJumpActionStarted(const FInputActionValue& Value)
{
    if (ControlledCharacter)
    {
        ControlledCharacter->Jump();
    }
}

// Jump action stopped callback
void PlayerInputHandler::OnJumpActionStopped(const FInputActionValue& Value)
{
    if (ControlledCharacter)
    {
        ControlledCharacter->StopJumping();
    }
}

// Move action callback
void PlayerInputHandler::OnMoveAction(const FInputActionValue& Value)
{
    if (ControlledCharacter)
    {
        // Get the input vector
        const FVector2D MovementVector = Value.Get<FVector2D>();

        // Get the character's forward and right vectors
        const FRotator Rotation = ControlledCharacter->GetControlRotation();
        const FRotator YawRotation(0, Rotation.Yaw, 0);

        const FVector ForwardDirection = FRotationMatrix(YawRotation).GetUnitAxis(EAxis::X);
        const FVector RightDirection = FRotationMatrix(YawRotation).GetUnitAxis(EAxis::Y);

        // Apply movement
        ControlledCharacter->AddMovementInput(ForwardDirection, MovementVector.Y);
        ControlledCharacter->AddMovementInput(RightDirection, MovementVector.X);
    }
}

// Look action callback
void PlayerInputHandler::OnLookAction(const FInputActionValue& Value)
{
    if (ControlledCharacter)
    {
        // Get the look input vector
        const FVector2D LookAxisVector = Value.Get<FVector2D>();

        // Add controller yaw and pitch input
        AddYawInput(LookAxisVector.X);
        AddPitchInput(LookAxisVector.Y);
    }
}