// PlayerInputHandler_1fb6a50cd62b2344.cpp
// Implementation of a player input handler class for Unreal Engine

#include "PlayerInputHandler_1fb6a50cd62b2344.h"
#include "GameFramework/PlayerController.h"
#include "GameFramework/Pawn.h"
#include "Engine/World.h"

// Constructor
APlayerInputHandler::APlayerInputHandler()
{
	// Set this actor to call Tick() every frame. You can turn this off to improve performance if you don't need it.
	PrimaryActorTick.bCanEverTick = true;
}

// Called when the game starts or when spawned
void APlayerInputHandler::BeginPlay()
{
	Super::BeginPlay();
	
	// Get reference to the player controller
	PlayerController = GetWorld()->GetFirstPlayerController();
	
	// Bind input actions
	if (PlayerController)
	{
		EnableInput(PlayerController);
	}
}

// Called every frame
void APlayerInputHandler::Tick(float DeltaTime)
{
	Super::Tick(DeltaTime);

	// Handle continuous input here if needed
}

// Setup player input component
void APlayerInputHandler::SetupPlayerInputComponent(UInputComponent* PlayerInputComponent)
{
	Super::SetupPlayerInputComponent(PlayerInputComponent);

	// Bind action mappings
	PlayerInputComponent->BindAction("Jump", IE_Pressed, this, &APlayerInputHandler::Jump);
	PlayerInputComponent->BindAction("Jump", IE_Released, this, &APlayerInputHandler::StopJumping);
	
	// Bind axis mappings
	PlayerInputComponent->BindAxis("MoveForward", this, &APlayerInputHandler::MoveForward);
	PlayerInputComponent->BindAxis("MoveRight", this, &APlayerInputHandler::MoveRight);
	PlayerInputComponent->BindAxis("Turn", this, &APlayerInputHandler::Turn);
	PlayerInputComponent->BindAxis("LookUp", this, &APlayerInputHandler::LookUp);
}

// Input action handlers
void APlayerInputHandler::Jump()
{
	// Handle jump action
	if (PlayerController && PlayerController->GetPawn())
	{
		PlayerController->GetPawn()->Jump();
	}
}

void APlayerInputHandler::StopJumping()
{
	// Handle stop jumping action
	if (PlayerController && PlayerController->GetPawn())
	{
		PlayerController->GetPawn()->StopJumping();
	}
}

// Input axis handlers
void APlayerInputHandler::MoveForward(float Value)
{
	// Handle forward/backward movement
	if (Value != 0.0f && PlayerController && PlayerController->GetPawn())
	{
		FRotator Rotation = PlayerController->GetPawn()->GetActorRotation();
	 FVector Direction = FRotationMatrix(Rotation).GetScaledAxis(EAxis::X);
	 PlayerController->GetPawn()->AddMovementInput(Direction, Value);
	}
}

void APlayerInputHandler::MoveRight(float Value)
{
	// Handle right/left movement
	if (Value != 0.0f && PlayerController && PlayerController->GetPawn())
	{
		FRotator Rotation = PlayerController->GetPawn()->GetActorRotation();
	 FVector Direction = FRotationMatrix(Rotation).GetScaledAxis(EAxis::Y);
	 PlayerController->GetPawn()->AddMovementInput(Direction, Value);
	}
}

void APlayerInputHandler::Turn(float Rate)
{
	// Handle turning (mouse X-axis)
	if (Rate != 0.0f && PlayerController && PlayerController->GetPawn())
	{
	 PlayerController->GetPawn()->AddControllerYawInput(Rate);
	}
}

void APlayerInputHandler::LookUp(float Rate)
{
	// Handle looking up/down (mouse Y-axis)
	if (Rate != 0.0f && PlayerController && PlayerController->GetPawn())
	{
	 PlayerController->GetPawn()->AddControllerPitchInput(Rate);
	}
}