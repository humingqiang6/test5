// PlayerInput_e9sOTr6wVd4l.h
// Declaration of player input handling class in Unreal Engine

#pragma once

#include "CoreMinimal.h"
#include "GameFramework/Pawn.h"
#include "PlayerInput_e9sOTr6wVd4l.generated.h"

UCLASS()
class UNREALPROJECT_API APlayerInput_e9sOTr6wVd4l : public APawn
{
	GENERATED_BODY()

public:
	// Sets default values for this pawn's properties
	APlayerInput_e9sOTr6wVd4l();

protected:
	// Called when the game starts or when spawned
	virtual void BeginPlay() override;

public:	
	// Called every frame
	virtual void Tick(float DeltaTime) override;

	// Called to bind functionality to input
	virtual void SetupPlayerInputComponent(class UInputComponent* PlayerInputComponent) override;

	// Input functions
	void MoveForward(float Value);
	void MoveRight(float Value);
	void Jump();
	void StopJumping();

private:
	// Player input state
	bool bPressedJump;
};