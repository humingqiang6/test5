// PlayerInputHandler.cpp
#include "PlayerInputHandler.h"
#include "GameFramework/Pawn.h"
#include "GameFramework/Controller.h"
#include "EnhancedInputComponent.h"
#include "EnhancedInputSubsystems.h"
#include "Engine/World.h"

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

	// Get the player controller
	APlayerController* PlayerController = Cast<APlayerController>(GetController());
	if (PlayerController)
	{
		// Add input mapping context
		if (UEnhancedInputLocalPlayerSubsystem* Subsystem = ULocalPlayer::GetSubsystem<UEnhancedInputLocalPlayerSubsystem>(PlayerController->GetLocalPlayer()))
		{
			// Note: You would typically add your input mapping context here
			// Subsystem->AddMappingContext(InputMappingContext, 0);
		}
	}
}

// Called every frame
void APlayerInputHandler::Tick(float DeltaTime)
{
	Super::Tick(DeltaTime);
}

// Called to bind functionality to input
void APlayerInputHandler::SetupInputComponent()
{
	Super::SetupInputComponent();

	// Cast the input component to enhanced input component
	if (UEnhancedInputComponent* EnhancedInputComponent = Cast<UEnhancedInputComponent>(InputComponent))
	{
		// Note: You would typically bind your input actions here
		// EnhancedInputComponent->BindAction(MoveAction, ETriggerEvent::Triggered, this, &APlayerInputHandler::MoveForward);
		// EnhancedInputComponent->BindAction(TurnAction, ETriggerEvent::Triggered, this, &APlayerInputHandler::Turn);
		// EnhancedInputComponent->BindAction(JumpAction, ETriggerEvent::Started, this, &APlayerInputHandler::Jump);
		// EnhancedInputComponent->BindAction(JumpAction, ETriggerEvent::Completed, this, &APlayerInputHandler::StopJumping);
	}
	else
	{
		// Fallback to basic input binding
		InputComponent->BindAxis("MoveForward", this, &APlayerInputHandler::MoveForward);
		InputComponent->BindAxis("MoveRight", this, &APlayerInputHandler::MoveRight);
		InputComponent->BindAxis("Turn", this, &APlayerInputHandler::Turn);
		InputComponent->BindAxis("LookUp", this, &APlayerInputHandler::LookUp);
		
		InputComponent->BindAction("Jump", IE_Pressed, this, &APlayerInputHandler::Jump);
		InputComponent->BindAction("Jump", IE_Released, this, &APlayerInputHandler::StopJumping);
	}
}

// Input action functions
void APlayerInputHandler::MoveForward(float Value)
{
	if (Value != 0.0f)
	{
		// Find the forward direction
		FRotator Rotation = GetControlRotation();
		FRotator YawRotation(0, Rotation.Yaw, 0);

		// Get forward vector
		FVector ForwardDirection = FRotationMatrix(YawRotation).GetUnitAxis(EAxis::X);

		// Add movement in that direction
		if (APawn* ControlledPawn = GetPawn())
		{
			ControlledPawn->AddMovementInput(ForwardDirection, Value);
		}
	}
}

void APlayerInputHandler::MoveRight(float Value)
{
	if (Value != 0.0f)
	{
		// Find the right direction
		FRotator Rotation = GetControlRotation();
		FRotator YawRotation(0, Rotation.Yaw, 0);

		// Get right vector
		FVector RightDirection = FRotationMatrix(YawRotation).GetUnitAxis(EAxis::Y);

		// Add movement in that direction
		if (APawn* ControlledPawn = GetPawn())
		{
			ControlledPawn->AddMovementInput(RightDirection, Value);
		}
	}
}

void APlayerInputHandler::Turn(float Rate)
{
	// Calculate delta for this frame from the rate information
	AddYawInput(Rate * 0.5f); // Scale turn rate
}

void APlayerInputHandler::LookUp(float Rate)
{
	// Calculate delta for this frame from the rate information
	AddPitchInput(Rate * 0.5f); // Scale look up/down rate
}

void APlayerInputHandler::Jump()
{
	if (APawn* ControlledPawn = GetPawn())
	{
		ControlledPawn->Jump();
	}
}

void APlayerInputHandler::StopJumping()
{
	if (APawn* ControlledPawn = GetPawn())
	{
		ControlledPawn->StopJumping();
	}
}