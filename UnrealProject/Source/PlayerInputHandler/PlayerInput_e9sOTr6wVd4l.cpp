// PlayerInput_e9sOTr6wVd4l.cpp
// Implementation of player input handling in Unreal Engine

#include "PlayerInput_e9sOTr6wVd4l.h"
#include "GameFramework/Pawn.h"
#include "GameFramework/PlayerController.h"
#include "Components/InputComponent.h"

// Sets default values
APlayerInput_e9sOTr6wVd4l::APlayerInput_e9sOTr6wVd4l()
{
 	// Set this pawn to call Tick() every frame.  You can turn this off to improve performance if you don't need it.
	PrimaryActorTick.bCanEverTick = true;

}

// Called when the game starts or when spawned
void APlayerInput_e9sOTr6wVd4l::BeginPlay()
{
	Super::BeginPlay();
	
}

// Called every frame
void APlayerInput_e9sOTr6wVd4l::Tick(float DeltaTime)
{
	Super::Tick(DeltaTime);

}

// Called to bind functionality to input
void APlayerInput_e9sOTr6wVd4l::SetupPlayerInputComponent(UInputComponent* PlayerInputComponent)
{
	Super::SetupPlayerInputComponent(PlayerInputComponent);

	// Binding input actions
	PlayerInputComponent->BindAction("Jump", IE_Pressed, this, &APlayerInput_e9sOTr6wVd4l::Jump);
	PlayerInputComponent->BindAction("Jump", IE_Released, this, &APlayerInput_e9sOTr6wVd4l::StopJumping);

	// Binding input axes
	PlayerInputComponent->BindAxis("MoveForward", this, &APlayerInput_e9sOTr6wVd4l::MoveForward);
	PlayerInputComponent->BindAxis("MoveRight", this, &APlayerInput_e9sOTr6wVd4l::MoveRight);
	
	// Binding camera inputs
	PlayerInputComponent->BindAxis("Turn", this, &APlayerInput_e9sOTr6wVd4l::AddControllerYawInput);
	PlayerInputComponent->BindAxis("LookUp", this, &APlayerInput_e9sOTr6wVd4l::AddControllerPitchInput);
}

void APlayerInput_e9sOTr6wVd4l::MoveForward(float Value)
{
	if ((Controller != nullptr) && (Value != 0.0f))
	{
		// find out which way is forward
		const FRotator Rotation = Controller->GetControlRotation();
		const FRotator YawRotation(0, Rotation.Yaw, 0);

		// get forward vector
		const FVector Direction = FRotationMatrix(YawRotation).GetUnitAxis(EAxis::X);
		AddMovementInput(Direction, Value);
	}
}

void APlayerInput_e9sOTr6wVd4l::MoveRight(float Value)
{
	if ((Controller != nullptr) && (Value != 0.0f))
	{
		// find out which way is right
		const FRotator Rotation = Controller->GetControlRotation();
		const FRotator YawRotation(0, Rotation.Yaw, 0);

		// get right vector
		const FVector Direction = FRotationMatrix(YawRotation).GetUnitAxis(EAxis::Y);
		AddMovementInput(Direction, Value);
	}
}

void APlayerInput_e9sOTr6wVd4l::Jump()
{
	bPressedJump = true;
}

void APlayerInput_e9sOTr6wVd4l::StopJumping()
{
	bPressedJump = false;
}