// PlayerInputHandler.cpp
// A C++ class for handling player input in Unreal Engine

#include "CoreMinimal.h"
#include "GameFramework/PlayerController.h"
#include "GameFramework/Character.h"
#include "GameFramework/CharacterMovementComponent.h"
#include "Components/InputComponent.h"

// Custom Player Controller class to handle input
class APlayerInputController : public APlayerController
{
	GENERATED_BODY()

public:
	// Constructor
	APlayerInputController();

protected:
	// Called when the game starts or when spawned
	virtual void BeginPlay() override;

	// Called to bind functionality to input
	virtual void SetupInputComponent() override;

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


APlayerInputController::APlayerInputController()
{
	// Set this controller to call Tick() every frame
	PrimaryActorTick.bCanEverTick = true;
}

void APlayerInputController::BeginPlay()
{
	Super::BeginPlay();
	
	// Cache reference to the controlled character
	ControlledCharacter = GetCharacter();
}

void APlayerInputController::SetupInputComponent()
{
	Super::SetupInputComponent();

	// Bind input actions
	InputComponent->BindAxis("MoveForward", this, &APlayerInputController::MoveForward);
	InputComponent->BindAxis("MoveRight", this, &APlayerInputController::MoveRight);
	InputComponent->BindAxis("Turn", this, &APlayerInputController::Turn);
	InputComponent->BindAxis("LookUp", this, &APlayerInputController::LookUp);
	
	InputComponent->BindAction("Jump", IE_Pressed, this, &APlayerInputController::Jump);
	InputComponent->BindAction("Jump", IE_Released, this, &APlayerInputController::StopJumping);
}

void APlayerInputController::MoveForward(float Value)
{
	if (ControlledCharacter && Value != 0.0f)
	{
		// Find forward direction
		const FRotator Rotation = GetControlRotation();
		const FRotator YawRotation(0, Rotation.Yaw, 0);

		// Get forward vector
		const FVector Direction = FRotationMatrix(YawRotation).GetUnitAxis(EAxis::X);
		ControlledCharacter->AddMovementInput(Direction, Value);
	}
}

void APlayerInputController::MoveRight(float Value)
{
	if (ControlledCharacter && Value != 0.0f)
	{
		// Find right direction
		const FRotator Rotation = GetControlRotation();
		const FRotator YawRotation(0, Rotation.Yaw, 0);

		// Get right vector
		const FVector Direction = FRotationMatrix(YawRotation).GetUnitAxis(EAxis::Y);
		ControlledCharacter->AddMovementInput(Direction, Value);
	}
}

void APlayerInputController::Turn(float Rate)
{
	// Calculate delta for this frame from the rate information
	AddYawInput(Rate * BaseTurnRate * GetWorld()->GetDeltaSeconds());
}

void APlayerInputController::LookUp(float Rate)
{
	// Calculate delta for this frame from the rate information
	AddPitchInput(Rate * BaseLookUpRate * GetWorld()->GetDeltaSeconds());
}

void APlayerInputController::Jump()
{
	if (ControlledCharacter)
	{
		ControlledCharacter->Jump();
	}
}

void APlayerInputController::StopJumping()
{
	if (ControlledCharacter)
	{
		ControlledCharacter->StopJumping();
	}
}