// PlayerInputHandler.cpp
#include "PlayerInputHandler.h"

// Constructor
APlayerInputHandler::APlayerInputHandler()
{
	// Set this controller to call Tick() every frame
	PrimaryActorTick.bCanEverTick = true;
}

// Called when the game starts or when spawned
void APlayerInputHandler::BeginPlay()
{
	Super::BeginPlay();
}

// Called to set up input bindings
void APlayerInputHandler::SetupInputComponent()
{
	Super::SetupInputComponent();

	// Bind actions to our input handler functions
	InputComponent->BindAction("Jump", IE_Pressed, this, &APlayerInputHandler::HandleJump);
	InputComponent->BindAxis("MoveForward", this, &APlayerInputHandler::HandleMoveForward);
	InputComponent->BindAxis("MoveRight", this, &APlayerInputHandler::HandleMoveRight);
	InputComponent->BindAxis("LookUp", this, &APlayerInputHandler::HandleLookUp);
	InputComponent->BindAxis("Turn", this, &APlayerInputHandler::HandleTurn);
}

// Input action handlers
void APlayerInputHandler::HandleJump()
{
	// Handle jump input
	if (GetPawn())
	{
		GetPawn()->Jump();
	}
}

void APlayerInputHandler::HandleMoveForward(float Value)
{
	// Handle forward/backward movement
	if (Value != 0.0f && GetPawn())
	{
		FRotator Rotation = GetControlRotation();
		FRotator YawRotation(0, Rotation.Yaw, 0);

		// Get forward vector
		FVector ForwardDirection = FRotationMatrix(YawRotation).GetUnitAxis(EAxis::X);

		// Add movement in that direction
		GetPawn()->AddMovementInput(ForwardDirection, Value);
	}
}

void APlayerInputHandler::HandleMoveRight(float Value)
{
	// Handle right/left movement
	if (Value != 0.0f && GetPawn())
	{
		FRotator Rotation = GetControlRotation();
		FRotator YawRotation(0, Rotation.Yaw, 0);

		// Get right vector
		FVector RightDirection = FRotationMatrix(YawRotation).GetUnitAxis(EAxis::Y);

		// Add movement in that direction
		GetPawn()->AddMovementInput(RightDirection, Value);
	}
}

void APlayerInputHandler::HandleLookUp(float Value)
{
	// Handle looking up/down
	AddPitchInput(Value);
}

void APlayerInputHandler::HandleTurn(float Value)
{
	// Handle turning left/right
	AddYawInput(Value);
}