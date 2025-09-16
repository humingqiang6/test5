// YDXRqxY2YhL9.cpp
// Implementation of Player Input Handler Class for Unreal Engine

#include "YDXRqxY2YhL9.h"
#include "GameFramework/Pawn.h"
#include "GameFramework/Controller.h"
#include "Engine/World.h"

AYDXRqxY2YhL9::AYDXRqxY2YhL9()
{
	// Set this controller to call Tick() every frame
	PrimaryActorTick.bCanEverTick = true;
}

void AYDXRqxY2YhL9::BeginPlay()
{
	Super::BeginPlay();
}

void AYDXRqxY2YhL9::Tick(float DeltaTime)
{
	Super::Tick(DeltaTime);
}

void AYDXRqxY2YhL9::SetupInputComponent()
{
	Super::SetupInputComponent();

	// Bind input actions
	InputComponent->BindAxis("MoveForward", this, &AYDXRqxY2YhL9::MoveForward);
	InputComponent->BindAxis("MoveRight", this, &AYDXRqxY2YhL9::MoveRight);
	InputComponent->BindAxis("Turn", this, &AYDXRqxY2YhL9::Turn);
	InputComponent->BindAxis("LookUp", this, &AYDXRqxY2YhL9::LookUp);

	InputComponent->BindAction("Jump", IE_Pressed, this, &AYDXRqxY2YhL9::Jump);
	InputComponent->BindAction("Jump", IE_Released, this, &AYDXRqxY2YhL9::StopJumping);
}

void AYDXRqxY2YhL9::MoveForward(float Value)
{
	if (Value != 0.0f)
	{
		APawn* ControlledPawn = GetPawn();
		if (ControlledPawn)
		{
			// Find forward direction
			const FRotator Rotation = ControlledPawn->GetActorRotation();
			const FVector Direction = FRotationMatrix(Rotation).GetScaledAxis(EAxis::X);
			ControlledPawn->AddMovementInput(Direction, Value);
		}
	}
}

void AYDXRqxY2YhL9::MoveRight(float Value)
{
	if (Value != 0.0f)
	{
		APawn* ControlledPawn = GetPawn();
		if (ControlledPawn)
		{
			// Find right direction
			const FRotator Rotation = ControlledPawn->GetActorRotation();
			const FVector Direction = FRotationMatrix(Rotation).GetScaledAxis(EAxis::Y);
			ControlledPawn->AddMovementInput(Direction, Value);
		}
	}
}

void AYDXRqxY2YhL9::Turn(float Value)
{
	AddYawInput(Value);
}

void AYDXRqxY2YhL9::LookUp(float Value)
{
	AddPitchInput(Value);
}

void AYDXRqxY2YhL9::Jump()
{
	APawn* ControlledPawn = GetPawn();
	if (ControlledPawn)
	{
		ControlledPawn->Jump();
	}
}

void AYDXRqxY2YhL9::StopJumping()
{
	APawn* ControlledPawn = GetPawn();
	if (ControlledPawn)
	{
		ControlledPawn->StopJumping();
	}
}